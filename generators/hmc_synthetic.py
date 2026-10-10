"""Generate the synthetic head-motion cases in ``data/synthetic/hmc/``.

Inputs for validating head-motion correction (FSL ``mcflirt`` as fMRIPrep runs it, and
larmorx's ``lx.mri.hmc``). Every series is sampled from one analytic head phantom (smooth
ellipsoids, ventricles, asymmetric blobs and a texture, so that all six rigid parameters are
identifiable) moved by a known rigid transform per volume. The phantom is evaluated at the
moved positions, so the motion carries no interpolation error. Noise is seeded.

- ``phantom/``: the phantom at rest, the reference for ``-reffile``: as stored by the
  scanner (LAS, negative determinant), x-flipped and stored RAS (the same physical image),
  and on a different grid (a reference that does not match the series).
- ``motion/``: small motion (fMRIPrep-like), large motion (up to 8 mm / 8°), and identical
  copies of one displaced volume (shows how each volume's search is initialised).
- ``orientation/``: the small-motion series stored RAS (x-flipped data, the same physical
  images), the same array with a RAS affine (a mirrored head), and the same array with an
  oblique affine.
- ``dtypes/``: the small-motion values as float32, float64, uint16 and uint8, and int16 with
  a scale factor.
- ``content/``: NaN voxels; an x-ramp series moved along x, whose alignment only an
  uncentred correlation can find; a series with a non-zero background moved far enough that
  the corrected volumes show the fill value.
- ``geometry/``: one volume (4D and 3D), two volumes, a 16 mm thin slab (four slices), and a
  10 × 10 × 8 image.

Each series has a JSON sidecar with the ground truth: the head motion per volume
(``motion_world``: 4 × 4 matrices in RAS mm, mapping a point of the head at rest to its
position in that volume), the six parameters it was built from, and the matrix an exact
registration to the reference must return in FSL's convention (``expected_fsl_mat``: test
volume FSL-mm to reference FSL-mm, FSL-mm being voxel index times voxel size with the x
index reversed when the affine's determinant is positive).

Run from the repository root, then regenerate the index::

    python generators/hmc_synthetic.py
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

import nibabel as nib
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "synthetic" / "hmc"
CATALOG = ROOT / "catalog" / "synthetic-hmc.toml"
PREFIX = "synthetic/hmc"

# The series grid: 44 x 52 x 32 voxels of 3.5 x 3.5 x 4 mm (154 x 182 x 128 mm), stored LAS
# like most scanner output (negative determinant: FSL's "radiological" order).
SHAPE = (44, 52, 32)
ZOOMS = (3.5, 3.5, 4.0)
TR = 2.0
HEAD_CENTRE = np.array([2.0, -6.0, 4.0])  # world mm; the centre of the motion
NOISE = 10.0  # standard deviation inside the head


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
        CASES.append(Case(path, ("hmc", "synthetic", *tags), doc, build))
        return build

    return register


# ------------------------------------------------------------------------------------------------
# Geometry


def las_affine(shape=SHAPE, zooms=ZOOMS) -> np.ndarray:
    """LAS voxel-to-world affine whose field of view is centred on the world origin."""
    a = np.diag([-zooms[0], zooms[1], zooms[2], 1.0])
    a[:3, 3] = -a[:3, :3] @ ((np.array(shape) - 1) / 2.0)
    return a


def ras_affine(shape=SHAPE, zooms=ZOOMS) -> np.ndarray:
    """The RAS affine covering the same voxels as ``las_affine`` with the x index reversed."""
    flip = np.eye(4)
    flip[0, 0] = -1.0
    flip[0, 3] = shape[0] - 1
    return las_affine(shape, zooms) @ flip


def rotation(rx: float, ry: float, rz: float) -> np.ndarray:
    """Right-handed rotation about the world x, then y, then z axes (radians)."""
    cx, sx, cy, sy, cz, sz = np.cos(rx), np.sin(rx), np.cos(ry), np.sin(ry), np.cos(rz), np.sin(rz)
    mx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    my = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    mz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return mz @ my @ mx


def head_motion(params: np.ndarray) -> np.ndarray:
    """4 x 4 world transform moving the head: rotation (degrees) about HEAD_CENTRE, then a
    translation (mm). ``params`` = (rx, ry, rz, tx, ty, tz)."""
    m = np.eye(4)
    r = rotation(*np.deg2rad(params[:3]))
    m[:3, :3] = r
    m[:3, 3] = HEAD_CENTRE - r @ HEAD_CENTRE + params[3:]
    return m


def fsl_from_world(affine: np.ndarray, shape) -> np.ndarray:
    """World (RAS mm) to FSL-mm: voxel index times voxel size, x reversed if det > 0."""
    zooms = np.sqrt((affine[:3, :3] ** 2).sum(axis=0))
    swap = np.eye(4)
    if np.linalg.det(affine[:3, :3]) > 0:
        swap[0, 0] = -1.0
        swap[0, 3] = shape[0] - 1
    return np.diag([*zooms, 1.0]) @ swap @ np.linalg.inv(affine)


def expected_fsl_mat(motion: np.ndarray, affine: np.ndarray, shape, ref_affine, ref_shape):
    """The matrix that maps a test volume's FSL-mm onto the reference's FSL-mm when the test
    volume shows the head moved by ``motion`` and the reference shows it at rest."""
    f_test = fsl_from_world(affine, shape)
    f_ref = fsl_from_world(ref_affine, ref_shape)
    return f_ref @ np.linalg.inv(motion) @ np.linalg.inv(f_test)


# ------------------------------------------------------------------------------------------------
# The phantom (head coordinates = world coordinates at rest, in mm)


def soft_ellipsoid(q: np.ndarray, centre, axes, width: float = 1.2) -> np.ndarray:
    d = (q - np.asarray(centre)) / np.asarray(axes)
    r = np.sqrt((d**2).sum(axis=-1))
    scale = float(np.mean(axes))
    return 0.5 * (1.0 + np.tanh((1.0 - r) * scale / width))


def phantom(q: np.ndarray) -> np.ndarray:
    """Intensity at world points ``q`` (..., 3) of the head at rest (BOLD-like contrast)."""
    p = q - HEAD_CENTRE
    scalp = soft_ellipsoid(p, (0, 0, 0), (66, 80, 56))
    brain = soft_ellipsoid(p, (0, 2, 2), (58, 72, 48))
    out = 260.0 * scalp + 560.0 * brain
    for side in (-1.0, 1.0):
        out += 650.0 * soft_ellipsoid(p, (side * 8.0, 6.0, 10.0), (5.0, 17.0, 8.0))
    blobs = [
        ((26, 30, 16), 7, 220),
        ((-31, -22, 20), 9, -180),
        ((14, -46, -12), 6, 260),
        ((-22, 42, -18), 8, 200),
        ((36, -8, -24), 6, -160),
        ((-4, 56, 22), 5, 240),
        ((-40, 10, -5), 7, 150),
    ]
    for centre, sigma, amp in blobs:
        out += amp * np.exp(-((p - np.asarray(centre)) ** 2).sum(axis=-1) / (2.0 * sigma**2))
    texture = (
        np.sin(2 * np.pi * (p @ np.array([0.031, 0.012, 0.004])) + 0.3)
        + np.sin(2 * np.pi * (p @ np.array([-0.008, 0.027, 0.015])) + 1.1)
        + np.sin(2 * np.pi * (p @ np.array([0.010, -0.006, 0.033])) + 2.0)
    )
    return out + 45.0 * brain * texture


def world_points(affine: np.ndarray, shape) -> np.ndarray:
    ijk = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), axis=-1)
    return ijk @ affine[:3, :3].T + affine[:3, 3]


def render(motion: np.ndarray, affine: np.ndarray, shape, rng, noise=NOISE) -> np.ndarray:
    """One volume: the phantom moved by ``motion``, plus Gaussian noise inside the head."""
    pts = world_points(affine, shape)
    inv = np.linalg.inv(motion)
    q = pts @ inv[:3, :3].T + inv[:3, 3]
    clean = phantom(q)
    if noise > 0:
        clean = clean + np.where(clean > 5.0, rng.normal(0.0, noise, clean.shape), 0.0)
    return np.clip(clean, 0.0, None)


def series(params: np.ndarray, affine, shape, seed: int, noise=NOISE) -> tuple[np.ndarray, list]:
    rng = np.random.default_rng(seed)
    motions = [head_motion(p) for p in params]
    vols = [render(m, affine, shape, rng, noise) for m in motions]
    return np.stack(vols, axis=-1), motions


def random_walk(n: int, seed: int, step_deg: float, step_mm: float, bound: float) -> np.ndarray:
    """Smooth random-walk motion parameters (degrees, mm) starting near rest."""
    rng = np.random.default_rng(seed)
    steps = rng.normal(0.0, 1.0, (n, 6)) * np.array([step_deg] * 3 + [step_mm] * 3)
    walk = np.cumsum(steps, axis=0)
    walk -= walk[0] * 0.5
    return np.clip(walk, -bound, bound)


# ------------------------------------------------------------------------------------------------
# Writing


def save(
    data: np.ndarray, path: Path, affine: np.ndarray, dtype, slope=None, inter=None, zooms4=TR
) -> None:
    arr = np.asarray(data)
    if np.issubdtype(np.dtype(dtype), np.integer):
        info = np.iinfo(dtype)
        arr = np.clip(np.round(arr), info.min, info.max)
    arr = arr.astype(dtype)
    img = nib.Nifti1Image(arr, affine)
    hdr = img.header
    hdr.set_xyzt_units("mm", "sec")
    zooms = tuple(np.sqrt((affine[:3, :3] ** 2).sum(axis=0)))
    hdr.set_zooms(zooms + ((zooms4,) if arr.ndim == 4 else ()))
    hdr.set_qform(affine, code=1)
    hdr.set_sform(affine, code=1)
    if slope is not None:
        hdr.set_slope_inter(slope, inter)
    nib.save(img, path)


def sidecar(
    path: Path, params, motions, affine, shape, ref_affine, ref_shape, notes: str, reference: str
) -> None:
    truth = {
        "notes": notes,
        "reference": reference,
        "head_centre_world_mm": [float(v) for v in HEAD_CENTRE],
        "params_deg_mm": [[float(v) for v in p] for p in params],
        "params_order": "rx ry rz (degrees, right-handed about world x, y, z, applied x then y then z) "
        "tx ty tz (mm), about head_centre_world_mm",
        "motion_world": [m.round(12).tolist() for m in motions],
        "expected_fsl_mat": [
            expected_fsl_mat(m, affine, shape, ref_affine, ref_shape).round(12).tolist()
            for m in motions
        ],
    }
    text = json.dumps(truth, indent=1, sort_keys=True) + "\n"
    path.with_name(path.name.replace(".nii.gz", ".json")).write_text(text, encoding="utf-8")


REF = "synthetic/hmc/phantom/ref.nii.gz"


def small_params() -> np.ndarray:
    return random_walk(12, seed=101, step_deg=0.35, step_mm=0.35, bound=1.5)


def large_params() -> np.ndarray:
    ramp = np.linspace(0.0, 1.0, 12)[:, None]
    target = np.array([6.0, -4.0, 8.0, 7.0, -8.0, 5.0])
    return ramp * target + random_walk(12, seed=102, step_deg=0.2, step_mm=0.2, bound=1.0)


# ------------------------------------------------------------------------------------------------
# phantom/


@case("phantom/ref.nii.gz", "reference")
def _(path):
    """The phantom at rest (int16, LAS), the -reffile reference of every series here."""
    vol = render(np.eye(4), las_affine(), SHAPE, np.random.default_rng(1))
    save(vol, path, las_affine(), np.int16)


@case("phantom/ref-ras.nii.gz", "reference")
def _(path):
    """The reference stored RAS (positive determinant): x-flipped data, the same physical
    image. FSL flips it back on reading, so it must give the same registration."""
    vol = render(np.eye(4), las_affine(), SHAPE, np.random.default_rng(1))
    save(vol[::-1], path, ras_affine(), np.int16)


@case("phantom/ref-grid2.nii.gz", "reference")
def _(path):
    """The phantom at rest on a different grid (40 x 48 x 30 voxels of 3.75 mm): a reference
    that does not match the series' grid."""
    shape, zooms = (40, 48, 30), (3.75, 3.75, 3.75)
    aff = las_affine(shape, zooms)
    save(render(np.eye(4), aff, shape, np.random.default_rng(2)), path, aff, np.int16)


# ------------------------------------------------------------------------------------------------
# motion/


@case("motion/small.nii.gz", "bold", "int16")
def _(path):
    """12 volumes (int16, LAS) with fMRIPrep-like motion: a smooth random walk within
    ±1.5° and ±1.5 mm."""
    params = small_params()
    data, motions = series(params, las_affine(), SHAPE, seed=11)
    save(data, path, las_affine(), np.int16)
    sidecar(
        path,
        params,
        motions,
        las_affine(),
        SHAPE,
        las_affine(),
        SHAPE,
        "small motion; reference phantom/ref.nii.gz",
        REF,
    )


@case("motion/large.nii.gz", "bold", "int16")
def _(path):
    """12 volumes drifting to 6°, -4°, 8° and 7, -8, 5 mm: tests the capture range and the
    use of the previous volume's estimate."""
    params = large_params()
    data, motions = series(params, las_affine(), SHAPE, seed=12)
    save(data, path, las_affine(), np.int16)
    sidecar(
        path,
        params,
        motions,
        las_affine(),
        SHAPE,
        las_affine(),
        SHAPE,
        "large drifting motion; reference phantom/ref.nii.gz",
        REF,
    )


@case("motion/identical-copies.nii.gz", "bold", "int16")
def _(path):
    """6 identical copies of one volume displaced by 4°, -3°, 2° and 3, -2, 2.5 mm. Volumes
    that start their search from the same estimate give bit-identical matrices."""
    params = np.tile(np.array([4.0, -3.0, 2.0, 3.0, -2.0, 2.5]), (6, 1))
    vol = render(head_motion(params[0]), las_affine(), SHAPE, np.random.default_rng(13))
    data = np.repeat(vol[..., None], 6, axis=-1)
    save(data, path, las_affine(), np.int16)
    motions = [head_motion(p) for p in params]
    sidecar(
        path,
        params,
        motions,
        las_affine(),
        SHAPE,
        las_affine(),
        SHAPE,
        "identical copies of one displaced volume",
        REF,
    )


# ------------------------------------------------------------------------------------------------
# orientation/


def _small_data():
    data, motions = series(small_params(), las_affine(), SHAPE, seed=11)
    return data, motions


@case("orientation/ras.nii.gz", "bold", "int16")
def _(path):
    """motion/small stored RAS: x-flipped data with a positive-determinant affine, the same
    physical images. Must give the same matrices as motion/small."""
    data, motions = _small_data()
    save(data[::-1], path, ras_affine(), np.int16)
    sidecar(
        path,
        small_params(),
        motions,
        ras_affine(),
        SHAPE,
        las_affine(),
        SHAPE,
        "motion/small stored RAS; reference phantom/ref.nii.gz",
        REF,
    )


@case("orientation/ras-unflipped.nii.gz", "bold", "int16")
def _(path):
    """motion/small's array unchanged with a RAS affine: a mirrored head whose x axis FSL
    reverses on reading. Its matrices are motion/small's conjugated by the x flip."""
    data, _ = _small_data()
    save(data, path, ras_affine(), np.int16)


@case("orientation/oblique.nii.gz", "bold", "int16")
def _(path):
    """motion/small's array with an oblique affine (20° about x, 10° about z, determinant
    still negative). FSL estimates in voxel coordinates, so the matrices must not change."""
    data, _ = _small_data()
    aff = las_affine()
    tilt = np.eye(4)
    tilt[:3, :3] = rotation(np.deg2rad(20.0), 0.0, np.deg2rad(10.0))
    save(data, path, tilt @ aff, np.int16)


# ------------------------------------------------------------------------------------------------
# dtypes/


@case("dtypes/float32.nii.gz", "bold", "float32")
def _(path):
    """motion/small's integer values stored as float32: same estimates; the output stays
    float32 (no truncation)."""
    data, _ = _small_data()
    save(np.round(data), path, las_affine(), np.float32)


@case("dtypes/float64.nii.gz", "bold", "float64")
def _(path):
    """motion/small's integer values stored as float64: the output is written as float64."""
    data, _ = _small_data()
    save(np.round(data), path, las_affine(), np.float64)


@case("dtypes/uint16.nii.gz", "bold", "uint16")
def _(path):
    """motion/small's values stored as uint16: FSL writes the output as int32."""
    data, _ = _small_data()
    save(data, path, las_affine(), np.uint16)


@case("dtypes/uint8.nii.gz", "bold", "uint8")
def _(path):
    """motion/small scaled to 0-250 and stored as uint8."""
    data, _ = _small_data()
    save(data * (250.0 / data.max()), path, las_affine(), np.uint8)


@case("dtypes/int16-scaled.nii.gz", "bold", "int16", "scaled")
def _(path):
    """motion/small stored as int16 with scl_slope 0.5 and scl_inter 10: FSL scales on
    reading and writes float32."""
    data, _ = _small_data()
    save((np.round(data) - 10.0) / 0.5, path, las_affine(), np.int16, slope=0.5, inter=10.0)


# ------------------------------------------------------------------------------------------------
# content/


@case("content/nan.nii.gz", "bold", "float32")
def _(path):
    """motion/small as float32 with 20 NaN voxels in volume 3 (inside the head)."""
    data, _ = _small_data()
    data = np.round(data).astype(np.float32)
    rng = np.random.default_rng(14)
    idx = rng.integers([12, 14, 8], [32, 38, 24], size=(20, 3))
    data[idx[:, 0], idx[:, 1], idx[:, 2], 3] = np.nan
    save(data, path, las_affine(), np.float32)


def _ramp(shift_mm: float) -> np.ndarray:
    pts = world_points(las_affine(), SHAPE)
    return 1000.0 + 6.0 * (pts[..., 0] - shift_mm)


@case("content/ramp-ref.nii.gz", "reference", "float32")
def _(path):
    """A linear ramp along world x filling the whole field of view (1000 + 6 x), float32."""
    save(_ramp(0.0), path, las_affine(), np.float32)


@case("content/ramp.nii.gz", "bold", "float32")
def _(path):
    """The ramp moved along x by 0, 2, 4, -3, 1.5 mm. A centred correlation cannot see a
    shift of a ramp (it changes only the offset); an uncentred one can."""
    shifts = [0.0, 2.0, 4.0, -3.0, 1.5]
    data = np.stack([_ramp(s) for s in shifts], axis=-1)
    save(data, path, las_affine(), np.float32)
    params = np.array([[0, 0, 0, s, 0, 0] for s in shifts], dtype=float)
    motions = [head_motion(p) for p in params]
    sidecar(
        path,
        params,
        motions,
        las_affine(),
        SHAPE,
        las_affine(),
        SHAPE,
        "ramp 1000 + 6 * world x, translated along x; reference content/ramp-ref.nii.gz",
        "synthetic/hmc/content/ramp-ref.nii.gz",
    )


@case("content/background.nii.gz", "bold", "int16")
def _(path):
    """6 volumes on a noisy background (about 100) translated up to 12 mm: the corrected
    volumes show what fills voxels whose source lies outside the field of view."""
    params = np.array(
        [
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 12, 0, 0],
            [0, 0, 0, 0, -12, 0],
            [0, 0, 0, 0, 0, 10],
            [3, 0, 0, -10, 6, 0],
            [0, 0, 5, 8, 8, -8],
        ],
        dtype=float,
    )
    rng = np.random.default_rng(15)
    motions = [head_motion(p) for p in params]
    vols = []
    for m in motions:
        v = render(m, las_affine(), SHAPE, rng)
        vols.append(v + 100.0 + rng.normal(0.0, 8.0, SHAPE))
    save(np.stack(vols, axis=-1), path, las_affine(), np.int16)
    sidecar(
        path,
        params,
        motions,
        las_affine(),
        SHAPE,
        las_affine(),
        SHAPE,
        "large translations over a non-zero background",
        REF,
    )


# ------------------------------------------------------------------------------------------------
# geometry/


@case("geometry/single-volume.nii.gz", "bold", "int16")
def _(path):
    """One volume, stored 4D (dim[4] = 1), displaced by 1°, 0.5°, -1° and 1, -0.5, 0.8 mm."""
    params = np.array([[1.0, 0.5, -1.0, 1.0, -0.5, 0.8]])
    data, motions = series(params, las_affine(), SHAPE, seed=16)
    save(data, path, las_affine(), np.int16)
    sidecar(path, params, motions, las_affine(), SHAPE, las_affine(), SHAPE, "one volume (4D)", REF)


@case("geometry/single-volume-3d.nii.gz", "int16")
def _(path):
    """The same volume stored as a 3D image."""
    params = np.array([[1.0, 0.5, -1.0, 1.0, -0.5, 0.8]])
    data, _ = series(params, las_affine(), SHAPE, seed=16)
    save(data[..., 0], path, las_affine(), np.int16)


@case("geometry/two-volumes.nii.gz", "bold", "int16")
def _(path):
    """Two volumes (the default reference is then volume 1)."""
    params = np.array([[0.5, -0.3, 0.8, 0.6, 0.2, -0.4], [-0.6, 0.4, -0.5, -0.8, 0.5, 0.3]])
    data, motions = series(params, las_affine(), SHAPE, seed=17)
    save(data, path, las_affine(), np.int16)
    sidecar(path, params, motions, las_affine(), SHAPE, las_affine(), SHAPE, "two volumes", REF)


THIN = (44, 52, 4)


@case("geometry/thin-slab.nii.gz", "bold", "int16")
def _(path):
    """8 volumes of a 4-slice slab (16 mm thick, under mcflirt's 20 mm field-of-view limit):
    mcflirt switches to in-plane registration (rotation about z, x and y translation)."""
    aff = las_affine(THIN)
    params = random_walk(8, seed=18, step_deg=0.5, step_mm=0.5, bound=2.0)
    params[:, [0, 1, 5]] *= 0.2
    data, motions = series(params, aff, THIN, seed=18)
    save(data, path, aff, np.int16)
    sidecar(path, params, motions, aff, THIN, aff, THIN, "thin slab; no reference file", "")


TINY = (10, 10, 8)


@case("geometry/tiny.nii.gz", "bold", "float32")
def _(path):
    """6 volumes of 10 x 10 x 8 voxels of 4 mm with a bright off-centre blob: at 8 mm
    mcflirt's reference grid is 5 x 5 x 4."""
    aff = las_affine(TINY, (4.0, 4.0, 4.0))
    params = random_walk(6, seed=19, step_deg=0.8, step_mm=0.6, bound=2.5)
    pts = world_points(aff, TINY)
    rng = np.random.default_rng(19)
    vols = []
    for p in params:
        inv = np.linalg.inv(head_motion(p))
        q = pts @ inv[:3, :3].T + inv[:3, 3] - HEAD_CENTRE
        v = 500.0 * np.exp(-((q - np.array([4.0, -3.0, 2.0])) ** 2).sum(-1) / (2 * 6.0**2))
        v += 300.0 * np.exp(-((q - np.array([-6.0, 5.0, -3.0])) ** 2).sum(-1) / (2 * 4.0**2))
        vols.append(v + rng.normal(0.0, 2.0, TINY))
    save(np.stack(vols, axis=-1), path, aff, np.float32)
    motions = [head_motion(p) for p in params]
    sidecar(path, params, motions, aff, TINY, aff, TINY, "tiny image; no reference file", "")


# ------------------------------------------------------------------------------------------------
# Build, check, catalog


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def toml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build_all(out: Path):
    if out.exists():
        shutil.rmtree(out)
    entries = []
    for c in CASES:
        target = out / c.path
        target.parent.mkdir(parents=True, exist_ok=True)
        c.build(target)
        entries.append((c.path, sha256(target), target.stat().st_size, c.tags, c.description))
        side = target.with_name(target.name.replace(".nii.gz", ".json"))
        if side.exists():
            rel = side.relative_to(out).as_posix()
            entries.append(
                (
                    rel,
                    sha256(side),
                    side.stat().st_size,
                    ("hmc", "synthetic", "json"),
                    f"Ground truth for {c.path}: head motion per volume and the "
                    "expected FSL matrices.",
                )
            )
    return entries


def _content(p: Path) -> bytes:
    raw = p.read_bytes()
    return gzip.decompress(raw) if p.suffix == ".gz" else raw


def check() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp) / "hmc"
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
        "# Generated by generators/hmc_synthetic.py; do not edit by hand.",
        "[collection]",
        'id = "synthetic-hmc"',
        'title = "Synthetic head-motion cases"',
        'licence = "CC0-1.0"',
        'source_url = "https://github.com/karellopez/larmorx-testdata/blob/main/generators/hmc_synthetic.py"',
        f'version = "nibabel {nib.__version__}, numpy {np.__version__}"',
        'description = "BOLD-like series of an analytic head phantom moved by known rigid transforms (ground truth in JSON sidecars): small and large motion, orientations, data types, NaNs, a ramp, a non-zero background, one and two volumes, a thin slab and a tiny image, for validating mcflirt-like head-motion correction."',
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
