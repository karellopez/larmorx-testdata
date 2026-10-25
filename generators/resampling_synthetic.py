"""Generate the synthetic resampling cases in ``data/synthetic/resampling/``.

Inputs for validating resampling tools (``antsApplyTransforms`` first). Each file isolates
behaviour that decides whether a port matches its reference:

- ``images/``: small phantoms in awkward geometries. Oblique, flipped, anisotropic,
  single-slice, qform-only, scaled integers, labels and a time series.
- ``references/``: output grids. One is aligned half a voxel off the input, so
  nearest-neighbour ties land exactly on voxel boundaries; one extends past the input, so the
  default value shows; plus an oblique grid and a single slice.
- ``transforms/``: every ITK transform type and file format ANTs reads, written by ITK
  itself (through ANTsPy and antsApplyTransforms): affines with centres, Euler (both
  rotation orders), versor rigid, similarity, translation, float and double precision,
  ``.mat``, ``.txt`` and ``.h5``. Also displacement fields, both ANTs' own (LPS, intent
  VECTOR) and a RAS field with intent DISPVECT, which ITK converts, and an ``.h5`` composite.

Images are written with nibabel; transforms are written by ITK, so their bytes are what ANTs
produces. Text transforms for classes ANTsPy cannot create (versor rigid, translation) are
written in ITK's text format directly. The output is deterministic.

Run from the repository root, then regenerate the index::

    python generators/resampling_synthetic.py
    python -m larmorx_testdata index

``--check`` regenerates into a temporary directory and compares with the committed files.
"""

from __future__ import annotations

import gzip
import hashlib
import shutil
import sys
import tempfile
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import nibabel as nib
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "synthetic" / "resampling"
CATALOG = ROOT / "catalog" / "synthetic-resampling.toml"
PREFIX = "synthetic/resampling"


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
        CASES.append(Case(path, ("resampling", "synthetic", *tags), doc, build))
        return build

    return register


# ------------------------------------------------------------------------------------------------
# Geometry and content helpers


def rotation(ax: float, ay: float, az: float) -> np.ndarray:
    cx, sx, cy, sy, cz, sz = np.cos(ax), np.sin(ax), np.cos(ay), np.sin(ay), np.cos(az), np.sin(az)
    rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return rz @ ry @ rx


def ras_affine(linear: np.ndarray, shape, center=(0.0, 0.0, 0.0)) -> np.ndarray:
    """An affine whose grid is centred on ``center`` (RAS mm)."""
    a = np.eye(4)
    a[:3, :3] = linear
    mid = (np.asarray(shape[:3], float) - 1) / 2
    a[:3, 3] = np.asarray(center) - linear @ mid
    return a


def world_points(shape, affine) -> np.ndarray:
    idx = np.stack(np.meshgrid(*(np.arange(n) for n in shape[:3]), indexing="ij"), -1)
    return idx @ affine[:3, :3].T + affine[:3, 3]


def phantom(shape, affine, seed: int = 0) -> np.ndarray:
    """A head-like phantom in world space: nested ellipsoids with sharp edges, smooth
    gradients and a little noise, so every interpolator has edges and texture to work on."""
    p = world_points(shape, affine)
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    r_out = (x / 13) ** 2 + (y / 15) ** 2 + (z / 11) ** 2
    r_in = ((x - 2) / 7) ** 2 + ((y + 1) / 9) ** 2 + (z / 6) ** 2
    data = np.where(r_out < 1, 400.0 + 6 * x - 3 * y + 2 * z, 0.0)
    data += np.where(r_in < 1, 350.0, 0.0)
    data += 80 * np.exp(-((x + 5) ** 2 + (y - 6) ** 2 + (z - 3) ** 2) / 8)
    data += np.random.default_rng(seed).normal(0, 5, size=data.shape)
    return data


def labels(shape, affine) -> np.ndarray:
    """Nested labelled regions (0 to 9) with diagonal boundaries."""
    p = world_points(shape, affine)
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    out = np.zeros(shape[:3], np.uint8)
    out[(x / 13) ** 2 + (y / 15) ** 2 + (z / 11) ** 2 < 1] = 1
    out[(out == 1) & (x + y > 2)] = 2
    out[(out == 1) & (z < -4)] = 3
    out[((x - 2) / 7) ** 2 + ((y + 1) / 9) ** 2 + (z / 6) ** 2 < 1] = 4
    out[(out == 4) & (x - z > 1)] = 5
    out[(x + 5) ** 2 + (y - 6) ** 2 + (z - 3) ** 2 < 9] = 9
    return out


def save(data, affine, path: Path, *, dtype=None, qform_code=1, sform_code=1, **header) -> None:
    img = nib.Nifti1Image(np.asarray(data, dtype=dtype), affine)
    img.header.set_qform(affine if qform_code else None, code=qform_code)
    img.header.set_sform(affine if sform_code else None, code=sform_code)
    img.header.set_xyzt_units("mm", "sec")
    for key, value in header.items():
        img.header[key] = value
    nib.save(img, path)


AXIAL_SHAPE = (30, 34, 26)
AXIAL = ras_affine(np.eye(3), AXIAL_SHAPE, center=(0.5, -0.5, 0.25))


# ------------------------------------------------------------------------------------------------
# Images


@case("images/axial-1mm.nii.gz", "image", "float32", "axis-aligned")
def _(path):
    """float32 phantom on an axis-aligned 1 mm RAS grid, the main input of the suite."""
    save(phantom(AXIAL_SHAPE, AXIAL), AXIAL, path, dtype=np.float32)


@case("images/labels-uint8.nii.gz", "image", "uint8", "labels", "axis-aligned")
def _(path):
    """uint8 label image (labels 0 to 9, nested regions with diagonal boundaries) on the
    axial 1 mm grid, for the label interpolators."""
    save(labels(AXIAL_SHAPE, AXIAL), AXIAL, path, dtype=np.uint8)


@case("images/oblique-anisotropic.nii.gz", "image", "float32", "oblique", "anisotropic")
def _(path):
    """float32 phantom on an oblique grid (rotated 12°, -7°, 20°) with 2.5 × 2 × 3 mm voxels;
    qform and sform both set (scanner)."""
    shape = (12, 16, 9)
    a = ras_affine(rotation(0.21, -0.12, 0.35) @ np.diag([2.5, 2.0, 3.0]), shape)
    save(phantom(shape, a, seed=1), a, path, dtype=np.float32)


@case("images/las-int16-scaled.nii.gz", "image", "int16", "scaled", "flipped")
def _(path):
    """int16 phantom in LAS orientation (x flipped) with scl_slope 0.37 and scl_inter 12.5:
    ITK rescales integer data through float32, nibabel in float64."""
    shape = (24, 26, 20)
    a = ras_affine(np.diag([-1.2, 1.2, 1.3]), shape)
    stored = np.round((phantom(shape, a, seed=2) - 12.5) / 0.37).astype(np.int16)
    img = nib.Nifti1Image(stored, a)
    img.header.set_qform(a, code=1)
    img.header.set_sform(a, code=1)
    img.header.set_xyzt_units("mm", "sec")
    img.header.set_slope_inter(0.37, 12.5)
    nib.save(img, path)


@case("images/qform-only-int8.nii", "image", "int8", "qform-only", "oblique")
def _(path):
    """int8 phantom with only a qform (sform code 0), oblique, uncompressed."""
    shape = (14, 15, 12)
    a = ras_affine(rotation(-0.1, 0.05, -0.3) @ np.diag([2.0, 2.0, 2.2]), shape)
    data = np.clip(phantom(shape, a, seed=3) / 8, -128, 127).astype(np.int8)
    save(data, a, path, dtype=np.int8, qform_code=1, sform_code=0)


@case("images/single-slice.nii.gz", "image", "float32", "single-slice")
def _(path):
    """float32 phantom with a single slice (32 × 28 × 1) of 1 × 1 × 4 mm voxels."""
    shape = (32, 28, 1)
    a = ras_affine(np.diag([1.0, 1.0, 4.0]), shape, center=(0, 0, 1.0))
    save(phantom(shape, a, seed=4), a, path, dtype=np.float32)


@case("images/series-float32.nii.gz", "image", "float32", "time-series", "4d")
def _(path):
    """4D float32 time series: 16 × 18 × 12 voxels of 2 × 2 × 2.5 mm, 6 volumes, TR 2 s, with
    signal that changes from volume to volume."""
    shape = (16, 18, 12)
    a = ras_affine(np.diag([2.0, 2.0, 2.5]), shape)
    base = phantom(shape, a, seed=5)
    vols = [base * (1 + 0.05 * np.sin(t)) + 10 * t for t in range(6)]
    save(np.stack(vols, -1), a, path, dtype=np.float32, pixdim=[1, 2, 2, 2.5, 2.0, 1, 1, 1])


# ------------------------------------------------------------------------------------------------
# Reference grids (data are zeros: only the grid matters)


@case("references/half-voxel-2mm.nii.gz", "reference", "axis-aligned", "ties")
def _(path):
    """2 mm grid whose voxel centres fall exactly half way between voxels of the axial 1 mm
    image: nearest-neighbour rounding ties on every axis."""
    a = AXIAL.copy()
    a[:3, :3] *= 2
    a[:3, 3] += 0.5
    save(np.zeros((15, 17, 13), np.uint8), a, path)


@case("references/oblique-1.5mm.nii.gz", "reference", "oblique")
def _(path):
    """Oblique 1.5 mm grid (rotated -9°, 14°, 6°) covering the phantom."""
    shape = (22, 24, 20)
    a = ras_affine(rotation(-0.16, 0.24, 0.1) @ np.diag([1.5, 1.5, 1.5]), shape, (1, 0, 0))
    save(np.zeros(shape, np.uint8), a, path)


@case("references/wide-fov.nii.gz", "reference", "axis-aligned", "outside")
def _(path):
    """3 mm grid about twice as wide as the phantom image: many voxels map outside the input
    (default value)."""
    shape = (20, 22, 18)
    save(np.zeros(shape, np.uint8), ras_affine(np.diag([3.0, 3.0, 3.0]), shape), path)


@case("references/single-slice-0.8mm.nii.gz", "reference", "single-slice")
def _(path):
    """Single-slice grid of 0.8 mm voxels through the phantom."""
    shape = (36, 40, 1)
    save(np.zeros(shape, np.uint8), ras_affine(np.diag([0.8, 0.8, 0.8]), shape, (0, 0, 1)), path)


# ------------------------------------------------------------------------------------------------
# Transforms (written by ITK through ANTsPy)


def _ants():
    import ants

    return ants


def _linear(kind: str, path: Path, *, precision="double", **kw) -> None:
    ants = _ants()
    t = ants.create_ants_transform(transform_type=kind, precision=precision, dimension=3, **kw)
    ants.write_transform(t, str(path))


AFFINE_MATRIX = rotation(0.08, -0.05, 0.12) @ np.array(
    [[1.06, 0.03, -0.02], [0.01, 0.94, 0.04], [-0.03, 0.02, 1.02]]
)


@case("transforms/affine-centered.mat", "transform", "affine", "mat")
def _(path):
    """AffineTransform_double_3_3 with a general matrix (rotation, scaling, shear), a
    translation and a non-zero centre, as antsRegistration writes them (MATLAB format)."""
    _linear(
        "AffineTransform",
        path,
        matrix=AFFINE_MATRIX,
        translation=(1.5, -2.25, 0.75),
        center=(0.35, -1.2, 2.4),
    )


@case("transforms/affine-centered.txt", "transform", "affine", "txt")
def _(path):
    """The same affine in ITK's text format."""
    _linear(
        "AffineTransform",
        path,
        matrix=AFFINE_MATRIX,
        translation=(1.5, -2.25, 0.75),
        center=(0.35, -1.2, 2.4),
    )


@case("transforms/affine-float.mat", "transform", "affine", "mat", "float")
def _(path):
    """AffineTransform_float_3_3 (single precision), as float registrations write them."""
    _linear(
        "AffineTransform",
        path,
        precision="float",
        matrix=AFFINE_MATRIX.T,
        translation=(-0.5, 1.0, -1.75),
        center=(1.0, 2.0, -3.0),
    )


@case("transforms/euler-centered.mat", "transform", "euler", "mat")
def _(path):
    """Euler3DTransform (rotation Rz·Rx·Ry) with a centre and a translation."""
    _linear(
        "Euler3DTransform",
        path,
        parameters=[0.09, -0.06, 0.15, 1.25, -0.5, 2.0],
        fixed_parameters=[0.4, -0.8, 1.6, 0.0],
    )


@case("transforms/euler-zyx.txt", "transform", "euler", "txt")
def _(path):
    """Euler3DTransform with ComputeZYX on (rotation Rz·Ry·Rx; fourth fixed parameter 1)."""
    _linear(
        "Euler3DTransform",
        path,
        parameters=[-0.07, 0.11, 0.05, -1.0, 0.25, 0.5],
        fixed_parameters=[0.0, 1.0, -2.0, 1.0],
    )


@case("transforms/similarity.mat", "transform", "similarity", "mat")
def _(path):
    """Similarity3DTransform: versor rotation, translation and isotropic scale 1.08."""
    _linear(
        "Similarity3DTransform",
        path,
        parameters=[0.03, -0.05, 0.07, 0.5, 1.5, -1.0, 1.08],
        fixed_parameters=[1.0, -1.0, 0.5],
    )


@case("transforms/versor-rigid.txt", "transform", "versor-rigid", "txt")
def _(path):
    """VersorRigid3DTransform (antsRegistration's rigid stage) in ITK's text format."""
    path.write_text(
        "#Insight Transform File V1.0\n#Transform 0\n"
        "Transform: VersorRigid3DTransform_double_3_3\n"
        "Parameters: 0.04 -0.03 0.06 -1.5 0.75 1.25\n"
        "FixedParameters: 0.5 -0.25 1\n"
    )


@case("transforms/translation.txt", "transform", "translation", "txt")
def _(path):
    """TranslationTransform (antsRegistration's translation stage) in ITK's text format."""
    path.write_text(
        "#Insight Transform File V1.0\n#Transform 0\n"
        "Transform: TranslationTransform_double_3_3\n"
        "Parameters: 2.5 -1.75 0.5\n"
        "FixedParameters:\n"
    )


def _field() -> tuple[np.ndarray, tuple, tuple, np.ndarray]:
    """A smooth displacement field (LPS mm, up to about 2.5 mm) on an oblique 2 mm grid
    covering the phantom: (vectors x×y×z×3, origin, spacing, direction) in ITK's terms."""
    shape = (20, 22, 18)
    direction = rotation(0.05, -0.04, 0.08)
    spacing = (2.0, 2.0, 2.0)
    origin = -(direction @ (np.multiply(spacing, np.subtract(shape, 1)) / 2))
    idx = np.stack(np.meshgrid(*(np.arange(n) for n in shape), indexing="ij"), -1)
    p = idx @ (direction * spacing).T + origin
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    field = np.stack(
        [
            2.0 * np.sin(x / 7) * np.cos(z / 9),
            -1.5 * np.cos(y / 6) * np.sin(x / 11),
            1.2 * np.sin((x + y) / 8),
        ],
        -1,
    ).astype(np.float32)
    return field, tuple(origin), spacing, direction


@case("transforms/warp-lps-vector.nii.gz", "transform", "displacement-field", "nifti")
def _(path):
    """Displacement field as ANTs writes it: a 5D NIfTI vector image (intent VECTOR) with
    LPS vectors, on an oblique 2 mm grid."""
    ants = _ants()
    field, origin, spacing, direction = _field()
    img = ants.from_numpy(
        field, origin=origin, spacing=spacing, direction=direction, has_components=True
    )
    ants.image_write(img, str(path))


@case("transforms/warp-ras-dispvect.nii.gz", "transform", "displacement-field", "nifti", "ras")
def _(path):
    """The same displacement as a RAS field with intent DISPVECT (written by nibabel), which
    ITK converts to LPS when reading."""
    field, origin, spacing, direction = _field()
    lps_to_ras = np.diag([-1.0, -1.0, 1.0])
    a = np.eye(4)
    a[:3, :3] = lps_to_ras @ direction @ np.diag(spacing)
    a[:3, 3] = lps_to_ras @ np.asarray(origin)
    ras = field * np.array([-1.0, -1.0, 1.0], np.float32)
    img = nib.Nifti1Image(ras[:, :, :, np.newaxis, :], a)
    img.header.set_intent("vector", (), "")
    img.header["intent_code"] = 1006  # NIFTI_INTENT_DISPVECT
    img.header.set_qform(a, code=1)
    img.header.set_sform(a, code=1)
    img.header.set_xyzt_units("mm", "sec")
    nib.save(img, path)


@case("transforms/composite-affine-warp.h5", "transform", "composite", "h5")
def _(path):
    """ITK HDF5 composite, as antsApplyTransforms -o CompositeTransform[...] writes it from
    -t warp-lps-vector.nii.gz -t affine-centered.mat (queue: affine, then field)."""
    ants = _ants()
    with tempfile.TemporaryDirectory() as tmp:
        warp, aff = Path(tmp) / "w.nii.gz", Path(tmp) / "a.mat"
        CASES_BY_PATH["transforms/warp-lps-vector.nii.gz"].build(warp)
        CASES_BY_PATH["transforms/affine-centered.mat"].build(aff)
        fn = ants.internal.get_lib_fn("antsApplyTransforms")
        code = fn(["-d", "3", "-o", f"CompositeTransform[{path}]", "-t", str(warp), "-t", str(aff)])
        if code != 0:
            raise RuntimeError("antsApplyTransforms failed to write the composite")


CASES_BY_PATH = {c.path: c for c in CASES}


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
    """What must be reproduced: decompressed bytes for gzip files, and for HDF5 files the names,
    types and values of the datasets. ITK's HDF5 writer stores object modification times,
    so the raw bytes of an ``.h5`` file change from run to run."""
    raw = p.read_bytes()
    if p.suffix == ".h5":
        import h5py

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
    """Regenerate into a temporary directory and compare with the committed files
    (decompressed content for gzip files)."""
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp) / "resampling"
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
    import ants

    entries = build_all(OUT)
    lines = [
        "# Generated by generators/resampling_synthetic.py; do not edit by hand.",
        "[collection]",
        'id = "synthetic-resampling"',
        'title = "Synthetic resampling cases"',
        'licence = "CC0-1.0"',
        'source_url = "https://github.com/karellopez/larmorx-testdata/blob/main/generators/resampling_synthetic.py"',
        f'version = "nibabel {nib.__version__}, numpy {np.__version__}, ANTsPy {ants.__version__} (ITK 5.4.5)"',
        'description = "Phantom images in awkward geometries, reference grids that provoke ties and out-of-image voxels, and every ITK transform type and file format ANTs reads, written by ITK itself, for validating resampling tools such as antsApplyTransforms."',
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
