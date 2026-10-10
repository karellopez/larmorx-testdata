"""Generate the synthetic BOLD-resampling cases in ``data/synthetic/series-resampling/``.

Inputs for validating one-shot BOLD resamplers (fMRIPrep's ``ResampleSeries``; larmorx's
``lx.transforms.resample_series``), which apply head motion, susceptibility distortion and the
transforms to a target space in one interpolation. Every file is small and seeded:

- ``series/``: 4D BOLD-like series (and one 3D reference volume) in the orientations that
  change what the resampler does: LAS with a negative qform determinant (fMRIPrep flips it to
  RAS before distortion correction), oblique RAS, an axis-permuted ALS grid, int16 and
  float32. Each has a BIDS sidecar with ``PhaseEncodingDirection`` and ``TotalReadoutTime``.
- ``transforms/``: head-motion transforms as fMRIPrep writes them (one ITK
  ``MatrixOffsetTransformBase_double_3_3`` per volume, centre 0), a boldref-to-anatomical
  affine with a centre of rotation (ITK text), and an anatomical-to-standard ITK composite
  (affine + displacement field, ``.h5``) in ITK's HDF5 layout.
- ``fieldmaps/``: smooth field maps in Hz on each target grid.
- ``references/``: target grids: each BOLD grid itself, an oblique 1.6 mm "anatomical" grid,
  a standard-space grid that is a subsample of the composite's field grid (so nitransforms
  looks displacements up instead of interpolating them) and one that is not.

Images are written with nibabel; the ``.h5`` composite with h5py. The output is
deterministic; run from the repository root, then regenerate the index::

    python generators/series_resampling_synthetic.py
    python -m larmorx_testdata index

``--check`` regenerates into a temporary directory and compares with the committed files.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import shutil
import sys
import tempfile
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import h5py
import nibabel as nib
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "synthetic" / "series-resampling"
CATALOG = ROOT / "catalog" / "synthetic-series-resampling.toml"
PREFIX = "synthetic/series-resampling"
LPS = np.diag([-1.0, -1.0, 1.0, 1.0])


@dataclass
class Case:
    path: str
    tags: tuple[str, ...]
    description: str
    build: Callable[[Path], None]


CASES: list[Case] = []


def case(path: str, *tags: str):
    def register(build: Callable[[Path], None]) -> Callable[[Path], None]:
        doc = " ".join((build.__doc__ or "").split())
        CASES.append(Case(path, ("resampling", "synthetic", "bold", *tags), doc, build))
        return build

    return register


# ------------------------------------------------------------------------------------------------
# Geometry and content


def rotation(ax: float, ay: float, az: float) -> np.ndarray:
    cx, sx, cy, sy, cz, sz = np.cos(ax), np.sin(ax), np.cos(ay), np.sin(ay), np.cos(az), np.sin(az)
    rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return rz @ ry @ rx


def grid_affine(linear: np.ndarray, shape, center=(0.0, 0.0, 0.0)) -> np.ndarray:
    """An affine whose grid is centred on ``center`` (RAS mm)."""
    a = np.eye(4)
    a[:3, :3] = linear
    mid = (np.asarray(shape[:3], float) - 1) / 2
    a[:3, 3] = np.asarray(center) - linear @ mid
    return a


def world(shape, affine) -> np.ndarray:
    idx = np.stack(np.meshgrid(*(np.arange(n) for n in shape[:3]), indexing="ij"), -1)
    return idx @ affine[:3, :3].T + affine[:3, 3]


def head(points: np.ndarray, seed: int) -> np.ndarray:
    """A head-like phantom at RAS points: nested ellipsoids with sharp edges, gradients, a
    small bright blob and noise, so cubic interpolation has edges and texture to work on."""
    x, y, z = points[..., 0], points[..., 1], points[..., 2]
    r_out = (x / 30) ** 2 + (y / 36) ** 2 + (z / 26) ** 2
    r_in = ((x - 4) / 16) ** 2 + ((y + 3) / 20) ** 2 + (z / 12) ** 2
    data = np.where(r_out < 1, 600.0 + 4 * x - 2 * y + 3 * z, 20.0)
    data += np.where(r_in < 1, 250.0, 0.0)
    data += 150 * np.exp(-((x + 10) ** 2 + (y - 12) ** 2 + (z - 6) ** 2) / 30)
    data += np.random.default_rng(seed).normal(0, 6, size=data.shape)
    return data


def motion(n: int, seed: int) -> list[np.ndarray]:
    """Rigid head motion (RAS, reference to volume): a seeded random walk of up to about 1°
    and 1 mm, the first volume at rest."""
    rng = np.random.default_rng(seed)
    angles = np.cumsum(rng.normal(0, 0.004, size=(n, 3)), axis=0)
    shifts = np.cumsum(rng.normal(0, 0.25, size=(n, 3)), axis=0)
    angles[0], shifts[0] = 0, 0
    out = []
    for a, s in zip(angles, shifts, strict=True):
        m = np.eye(4)
        m[:3, :3] = rotation(*a)
        m[:3, 3] = s
        out.append(m)
    return out


def series(shape, affine, n: int, moves: list[np.ndarray], seed: int) -> np.ndarray:
    """The phantom seen through each volume's motion, with a slow signal change."""
    pts = world(shape, affine)
    vols = []
    for t in range(n):
        inv = np.linalg.inv(moves[t])  # where each voxel of volume t sits in the reference
        p = pts @ inv[:3, :3].T + inv[:3, 3]
        vols.append(head(p, seed + t) * (1 + 0.01 * np.sin(t)))
    return np.stack(vols, -1)


def field_hz(shape, affine, seed: int) -> np.ndarray:
    """A smooth field map in Hz: a few broad Gaussian off-resonance regions (up to ±120 Hz,
    as near the sinuses) on a gentle linear gradient."""
    rng = np.random.default_rng(seed)
    p = world(shape, affine)
    hz = 0.6 * p[..., 1] - 0.4 * p[..., 2]
    for _ in range(4):
        c = rng.uniform(-25, 25, size=3)
        width = rng.uniform(8, 16)
        amp = rng.uniform(-120, 120)
        hz += amp * np.exp(-np.sum((p - c) ** 2, axis=-1) / (2 * width**2))
    return hz


def save(data, affine, path: Path, *, dtype, tr: float | None = None) -> None:
    img = nib.Nifti1Image(np.asarray(data).astype(dtype), affine)
    img.header.set_qform(affine, code=1)
    img.header.set_sform(affine, code=1)
    img.header.set_xyzt_units("mm", "sec")
    if tr is not None:
        img.header["pixdim"][4] = tr
    nib.save(img, path)


def sidecar(path: Path, pe: str, trt: float, tr: float) -> None:
    path.write_text(
        json.dumps(
            {"PhaseEncodingDirection": pe, "TotalReadoutTime": trt, "RepetitionTime": tr},
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def itk_text(path: Path, mats: list[np.ndarray], centres: list, kind: str) -> None:
    """ITK text transforms from RAS matrices (ITK stores them in LPS)."""
    lines = ["#Insight Transform File V1.0"]
    for i, (m, c) in enumerate(zip(mats, centres, strict=True)):
        lps = LPS @ m @ LPS
        params = list(lps[:3, :3].ravel()) + list(lps[:3, 3])
        lines += [
            f"#Transform {i}",
            f"Transform: {kind}",
            "Parameters: " + " ".join(f"{v:.17g}" for v in params),
            "FixedParameters: " + " ".join(f"{v:.17g}" for v in c),
        ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def centred(m_ras: np.ndarray, centre_lps) -> tuple[np.ndarray, list]:
    """The ITK parameters (as a RAS matrix) of ``m_ras`` stored with a centre of rotation:
    ITK maps ``x`` to ``A (x - c) + t' + c``, so ``t' = t + A c - c``."""
    c = np.asarray(centre_lps, float)
    lps = LPS @ m_ras @ LPS
    shifted = lps.copy()
    shifted[:3, 3] = lps[:3, 3] + lps[:3, :3] @ c - c
    return LPS @ shifted @ LPS, list(c)


# ------------------------------------------------------------------------------------------------
# Grids

N_VOLS = 8
LAS_SHAPE = (20, 22, 14)
LAS = grid_affine(rotation(0.06, -0.04, 0.09) @ np.diag([-3.2, 3.2, 3.6]), LAS_SHAPE, (1.5, -2, 3))
RAS_SHAPE = (18, 20, 16)
RAS = grid_affine(rotation(-0.12, 0.08, -0.05) @ np.diag([3.0, 3.0, 3.3]), RAS_SHAPE, (-1, 1.5, 0))
# Axis-permuted: voxel i runs anterior to posterior, j right to left, k inferior to superior.
ALS_SHAPE = (16, 18, 12)
ALS = grid_affine(
    rotation(0.03, 0.02, 0.04) @ np.array([[0, -3.1, 0], [-3.1, 0, 0], [0, 0, 3.8]]),
    ALS_SHAPE,
    (0.5, 0.5, -1),
)
ANAT_SHAPE = (36, 42, 32)
ANAT = grid_affine(rotation(0.02, 0.05, -0.03) @ np.diag([1.6, 1.6, 1.7]), ANAT_SHAPE, (0, 0, 2))
FIELD_SHAPE = (34, 40, 30)
FIELD = grid_affine(np.diag([2.0, 2.0, 2.0]), FIELD_SHAPE, (0.0, 0.0, 0.0))
# Every second node of the field grid: every target point lands on a field node.
STD_ON_SHAPE = (17, 20, 15)
STD_ON = FIELD @ np.diag([2.0, 2.0, 2.0, 1.0])
STD_OFF_SHAPE = (24, 28, 22)
STD_OFF = grid_affine(np.diag([2.7, 2.7, 2.7]), STD_OFF_SHAPE, (0.4, -0.3, 0.2))


# ------------------------------------------------------------------------------------------------
# Series


@case("series/bold-las-int16.nii.gz", "series", "4d", "int16", "las", "oblique")
def _(path):
    """int16 BOLD-like series, 20 × 22 × 14 voxels of 3.2 × 3.2 × 3.6 mm, 8 volumes, TR 2 s,
    LAS and oblique (negative qform determinant): fMRIPrep reorients it to RAS before
    distortion correction. Its motion is in transforms/hmc-las.txt; sidecar PE j-, readout
    0.042 s."""
    data = series(LAS_SHAPE, LAS, N_VOLS, motion(N_VOLS, 11), seed=100)
    save(np.round(data), LAS, path, dtype=np.int16, tr=2.0)


@case("series/bold-las-int16.json", "series", "sidecar")
def _(path):
    """BIDS sidecar of bold-las-int16: PhaseEncodingDirection j-, TotalReadoutTime 0.042 s."""
    sidecar(path, "j-", 0.042, 2.0)


@case("series/bold-ras-float32.nii.gz", "series", "4d", "float32", "oblique")
def _(path):
    """float32 series, 18 × 20 × 16 voxels of 3 × 3 × 3.3 mm, 8 volumes, TR 1.5 s, oblique
    RAS. Motion in transforms/hmc-ras.txt; sidecar PE i, readout 0.035 s."""
    data = series(RAS_SHAPE, RAS, N_VOLS, motion(N_VOLS, 12), seed=200)
    save(data, RAS, path, dtype=np.float32, tr=1.5)


@case("series/bold-ras-float32.json", "series", "sidecar")
def _(path):
    """BIDS sidecar of bold-ras-float32: PhaseEncodingDirection i, TotalReadoutTime 0.035 s."""
    sidecar(path, "i", 0.035, 1.5)


@case("series/bold-als-float32.nii.gz", "series", "4d", "float32", "permuted-axes")
def _(path):
    """float32 series on an axis-permuted grid (i runs A to P, j R to L), 16 × 18 × 12
    voxels, 8 volumes, TR 2.5 s; ensure_positive_cosines flips both in-plane axes and keeps
    their order. Motion in transforms/hmc-als.txt; sidecar PE k-, readout 0.05 s."""
    data = series(ALS_SHAPE, ALS, N_VOLS, motion(N_VOLS, 13), seed=300)
    save(data, ALS, path, dtype=np.float32, tr=2.5)


@case("series/bold-als-float32.json", "series", "sidecar")
def _(path):
    """BIDS sidecar of bold-als-float32: PhaseEncodingDirection k-, TotalReadoutTime 0.05 s."""
    sidecar(path, "k-", 0.05, 2.5)


@case("series/sbref-las-float32.nii.gz", "series", "3d", "float32", "las")
def _(path):
    """A single float32 volume on the LAS grid (an sbref or boldref), resampled as a 3D
    image."""
    data = series(LAS_SHAPE, LAS, 1, motion(1, 14), seed=400)[..., 0]
    save(data, LAS, path, dtype=np.float32)


# ------------------------------------------------------------------------------------------------
# Transforms


@case("transforms/hmc-las.txt", "transform", "hmc", "itk-text")
def _(path):
    """Head motion of bold-las-int16: 8 ITK MatrixOffsetTransformBase_double_3_3 transforms
    (boldref to each volume, LPS, centre 0), as fMRIPrep's from-orig_to-boldref hmc files."""
    m = motion(N_VOLS, 11)
    itk_text(path, m, [[0.0, 0.0, 0.0]] * N_VOLS, "MatrixOffsetTransformBase_double_3_3")


@case("transforms/hmc-ras.txt", "transform", "hmc", "itk-text")
def _(path):
    """Head motion of bold-ras-float32 (8 transforms, as hmc-las.txt)."""
    m = motion(N_VOLS, 12)
    itk_text(path, m, [[0.0, 0.0, 0.0]] * N_VOLS, "MatrixOffsetTransformBase_double_3_3")


@case("transforms/hmc-als.txt", "transform", "hmc", "itk-text")
def _(path):
    """Head motion of bold-als-float32 (8 transforms, as hmc-las.txt)."""
    m = motion(N_VOLS, 13)
    itk_text(path, m, [[0.0, 0.0, 0.0]] * N_VOLS, "MatrixOffsetTransformBase_double_3_3")


def _boldref2anat() -> np.ndarray:
    m = np.eye(4)
    m[:3, :3] = rotation(0.03, -0.02, 0.025) * 1.01
    m[:3, 3] = [1.2, -2.1, 0.8]
    return m


@case("transforms/boldref2anat.txt", "transform", "affine", "itk-text", "centred")
def _(path):
    """Boldref-to-anatomical affine (image mode: maps anatomical points to boldref points),
    ITK AffineTransform_double_3_3 with a centre of rotation, as a coregistration writes it."""
    m, c = centred(_boldref2anat(), [-4.5, 6.25, 2.0])
    itk_text(path, [m], [c], "AffineTransform_double_3_3")


@case("transforms/anat2std-composite.h5", "transform", "composite", "h5", "warp")
def _(path):
    """Anatomical-to-standard ITK composite in ITK's HDF5 layout: an AffineTransform_double_3_3
    (with a centre) then a DisplacementFieldTransform_float_3_3 on a 2 mm grid of 34 × 40 × 30
    (smooth displacements up to about 3 mm, LPS), the queue fMRIPrep's *_xfm.h5 files have."""
    rng = np.random.default_rng(21)
    aff = np.eye(4)
    aff[:3, :3] = rotation(-0.02, 0.015, 0.03) @ np.diag([1.03, 0.98, 1.01])
    aff[:3, 3] = [-1.0, 2.5, -1.5]
    m, centre = centred(aff, [1.0, -2.0, 3.0])
    lps = LPS @ m @ LPS
    p = world(FIELD_SHAPE, FIELD)
    disp = np.zeros((*FIELD_SHAPE, 3))
    for c in range(3):
        for _ in range(3):
            ctr = rng.uniform(-20, 20, size=3)
            w = rng.uniform(10, 18)
            disp[..., c] += rng.uniform(-3, 3) * np.exp(-np.sum((p - ctr) ** 2, -1) / (2 * w**2))
    disp_lps = disp * np.array([-1.0, -1.0, 1.0])
    # ITK fixed parameters: size, origin (LPS), spacing, direction (LPS, row-major).
    grid_lps = LPS @ FIELD
    fixed = np.concatenate(
        [FIELD_SHAPE, grid_lps[:3, 3], [2.0, 2.0, 2.0], (grid_lps[:3, :3] / 2.0).ravel()]
    )
    params = np.moveaxis(disp_lps, -1, 0).reshape(-1, order="F").astype(np.float32)
    string = h5py.string_dtype("ascii")

    def text(group, name, value):
        group.create_dataset(name, data=np.array([value], dtype=object), dtype=string)

    with h5py.File(path, "w") as f:
        text(f, "ITKVersion", "5.4.5")
        text(f, "HDFVersion", "1.14.6")
        text(f, "OSName", "Linux")
        text(f, "OSVersion", "synthetic")
        g = f.create_group("TransformGroup")
        text(g.create_group("0"), "TransformType", "CompositeTransform_double_3_3")
        g1 = g.create_group("1")
        text(g1, "TransformType", "AffineTransform_double_3_3")
        g1.create_dataset("TransformFixedParameters", data=np.array(centre, dtype=np.float64))
        g1.create_dataset(
            "TransformParameters",
            data=np.concatenate([lps[:3, :3].ravel(), lps[:3, 3]]).astype(np.float64),
        )
        g2 = g.create_group("2")
        text(g2, "TransformType", "DisplacementFieldTransform_float_3_3")
        g2.create_dataset("TransformFixedParameters", data=fixed.astype(np.float64))
        g2.create_dataset("TransformParameters", data=params)


# ------------------------------------------------------------------------------------------------
# Targets and field maps


def _grid(shape, affine, path):
    save(np.zeros(shape, np.float32), affine, path, dtype=np.float32)


@case("references/boldref-las.nii.gz", "reference", "las")
def _(path):
    """The BOLD grid of bold-las-int16 as a 3D float32 image: fMRIPrep's native (boldref)
    target."""
    _grid(LAS_SHAPE, LAS, path)


@case("references/boldref-ras.nii.gz", "reference", "oblique")
def _(path):
    """The BOLD grid of bold-ras-float32 (native target)."""
    _grid(RAS_SHAPE, RAS, path)


@case("references/boldref-als.nii.gz", "reference", "permuted-axes")
def _(path):
    """The BOLD grid of bold-als-float32 (native target)."""
    _grid(ALS_SHAPE, ALS, path)


@case("references/anat-1.6mm.nii.gz", "reference", "oblique")
def _(path):
    """An oblique 1.6 × 1.6 × 1.7 mm anatomical grid of 36 × 42 × 32, the T1w-space target."""
    _grid(ANAT_SHAPE, ANAT, path)


@case("references/std-4mm-on-field.nii.gz", "reference", "standard", "on-grid")
def _(path):
    """A 4 mm standard-space grid made of every second node of the composite's field grid:
    every target point lands on a field node, so nitransforms looks the displacement up."""
    _grid(STD_ON_SHAPE, STD_ON, path)


@case("references/std-2.7mm.nii.gz", "reference", "standard")
def _(path):
    """A 2.7 mm standard-space grid that does not fall on the field's nodes, so displacements
    are interpolated (cubic, NaN outside the field)."""
    _grid(STD_OFF_SHAPE, STD_OFF, path)


@case("fieldmaps/fmap-hz-boldref-las.nii.gz", "fieldmap", "las")
def _(path):
    """Field map in Hz on the bold-las grid (smooth, up to about ±120 Hz)."""
    save(field_hz(LAS_SHAPE, LAS, 31), LAS, path, dtype=np.float32)


@case("fieldmaps/fmap-hz-boldref-ras.nii.gz", "fieldmap", "oblique")
def _(path):
    """Field map in Hz on the bold-ras grid."""
    save(field_hz(RAS_SHAPE, RAS, 32), RAS, path, dtype=np.float32)


@case("fieldmaps/fmap-hz-boldref-als.nii.gz", "fieldmap", "permuted-axes")
def _(path):
    """Field map in Hz on the bold-als grid."""
    save(field_hz(ALS_SHAPE, ALS, 33), ALS, path, dtype=np.float32)


@case("fieldmaps/fmap-hz-anat.nii.gz", "fieldmap", "oblique")
def _(path):
    """Field map in Hz on the anatomical grid."""
    save(field_hz(ANAT_SHAPE, ANAT, 34), ANAT, path, dtype=np.float32)


@case("fieldmaps/fmap-hz-std-4mm.nii.gz", "fieldmap", "standard")
def _(path):
    """Field map in Hz on the 4 mm standard grid."""
    save(field_hz(STD_ON_SHAPE, STD_ON, 35), STD_ON, path, dtype=np.float32)


@case("fieldmaps/fmap-hz-std-2.7mm.nii.gz", "fieldmap", "standard")
def _(path):
    """Field map in Hz on the 2.7 mm standard grid."""
    save(field_hz(STD_OFF_SHAPE, STD_OFF, 36), STD_OFF, path, dtype=np.float32)


# ------------------------------------------------------------------------------------------------
# Build, check, catalog


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def toml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build_all(out: Path) -> list[tuple[str, str, int, tuple[str, ...], str]]:
    if out.exists():
        shutil.rmtree(out)
    entries = []
    for c in CASES:
        target = out / c.path
        target.parent.mkdir(parents=True, exist_ok=True)
        c.build(target)
        entries.append((c.path, sha256(target), target.stat().st_size, c.tags, c.description))
    produced = {p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()}
    if produced != {e[0] for e in entries}:
        raise RuntimeError(f"unlisted files: {sorted(produced - {e[0] for e in entries})}")
    return entries


def _content(p: Path) -> bytes:
    """Decompressed bytes for gzip files; names, types and values of the datasets for HDF5
    (h5py stores object modification times, so the raw bytes can change between runs)."""
    raw = p.read_bytes()
    if p.suffix == ".h5":
        parts: list[bytes] = []
        with h5py.File(p, "r") as f:

            def visit(name, obj):
                if isinstance(obj, h5py.Dataset):
                    value = np.asarray(obj[()])
                    parts.append(f"{name}:{value.dtype}:{value.shape}:".encode())
                    parts.append(
                        b"|".join(map(bytes, value.ravel()))
                        if value.dtype == object
                        else value.tobytes()
                    )

            f.visititems(visit)
        return b"\n".join(parts)
    return gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw


def check() -> int:
    """Regenerate into a temporary directory and compare with the committed files."""
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp) / "series-resampling"
        build_all(fresh)
        names = {p.relative_to(fresh).as_posix() for p in fresh.rglob("*") if p.is_file()}
        old = {p.relative_to(OUT).as_posix() for p in OUT.rglob("*") if p.is_file()}
        problems = [f"only in one side: {n}" for n in sorted(names ^ old)]
        problems += [
            f"content differs: {n}"
            for n in sorted(names & old)
            if _content(fresh / n) != _content(OUT / n)
        ]
    for line in problems:
        print(line, file=sys.stderr)
    print(
        "generator reproduces the committed files"
        if not problems
        else f"{len(problems)} difference(s)",
        file=sys.stderr,
    )
    return 1 if problems else 0


def main() -> int:
    if "--check" in sys.argv[1:]:
        return check()
    entries = build_all(OUT)
    lines = [
        "# Generated by generators/series_resampling_synthetic.py; do not edit by hand.",
        "[collection]",
        'id = "synthetic-series-resampling"',
        'title = "Synthetic BOLD series, field maps and transforms for one-shot resampling"',
        'licence = "CC0-1.0"',
        'source_url = "https://github.com/karellopez/larmorx-testdata/blob/main/generators/series_resampling_synthetic.py"',
        f'version = "nibabel {nib.__version__}, numpy {np.__version__}, h5py {h5py.__version__}"',
        'description = "Seeded BOLD-like series in LAS, oblique RAS and axis-permuted orientations with their head-motion transforms, field maps in Hz, a boldref-to-anatomical affine, an ITK composite (affine + displacement field) and target grids on and off the field grid, for validating one-shot BOLD resamplers such as fMRIPrep\'s ResampleSeries."',
        "",
    ]
    for rel, digest, size, tags, desc in sorted(entries):
        lines += [
            "[[files]]",
            f"path = {toml_str(f'{PREFIX}/{rel}')}",
            f'sha256 = "{digest}"',
            f"size = {size}",
            'tier = "smoke"',
            "tags = [" + ", ".join(toml_str(t) for t in tags) + "]",
            f"description = {toml_str(desc)}",
            "",
        ]
    CATALOG.write_text("\n".join(lines), encoding="utf-8")
    print(
        f"{len(entries)} files, {sum(e[2] for e in entries)} bytes -> {CATALOG.relative_to(ROOT)}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
