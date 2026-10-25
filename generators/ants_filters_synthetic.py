"""Generate the synthetic cases for the ANTs image filters in ``data/synthetic/ants-filters/``.

Small, seeded images for validating ports of ANTs' ``ImageMath``, ``ThresholdImage``,
``MultiplyImages`` and the ITK filters behind them (thresholds, Otsu, histograms and quantiles,
arithmetic, morphology, connected components, distance maps, smoothing). Each file provokes a
behaviour that decides whether a port matches ANTs bit for bit; the descriptions in the catalog
say which. The builders are the same as larmorx's ``larmorx_validation.parity.ants_inputs``
(which builds them on the fly until this collection is published), so the files are identical.

Run from the repository root, then regenerate the index::

    python generators/ants_filters_synthetic.py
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
from pathlib import Path

import nibabel as nib
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "synthetic" / "ants-filters"
CATALOG = ROOT / "catalog" / "synthetic-ants-filters.toml"
PREFIX = "synthetic/ants-filters"
SHAPE = (32, 40, 28)
DESCRIP = b"larmorx-testdata ants-filters phantom"

#: name -> (description, builder writing the file)
BUILDERS: dict[str, tuple[str, Callable[[Path], None]]] = {}
TAGS = {
    "head-float32": ("image", "float32", "oblique"),
    "head-int16-scaled": ("image", "int16", "scaled", "oblique"),
    "head-outliers": ("image", "float32", "outliers", "nonfinite"),
    "head-first-voxel-max": ("image", "float32", "edge-case"),
    "head-posinf": ("image", "float32", "nonfinite", "edge-case"),
    "operand-zeros": ("image", "float32", "operand"),
    "operand-larger": ("image", "float32", "operand", "edge-case"),
    "constant": ("image", "float32", "edge-case"),
    "int32-large": ("image", "int32", "edge-case"),
    "series-4d": ("image", "float32", "4d"),
    "slice-2d": ("image", "float32", "2d"),
    "negative-pixdim-qform": ("image", "float32", "geometry"),
    "las-sform-only": ("image", "float32", "geometry"),
    "brain-uint8": ("mask", "uint8"),
    "fractional-float32": ("mask", "float32", "edge-case"),
    "tissues-int16": ("mask", "labels", "int16"),
    "gm-probseg": ("probseg", "float32"),
    "components-uint8": ("labels", "uint8", "components"),
    "holes-uint8": ("labels", "uint8", "holes"),
    "thin-3-slices": ("image", "float32", "edge-case"),
    "tiny-4": ("image", "float32", "edge-case"),
    "hole-first-slice-uint8": ("labels", "uint8", "holes", "edge-case"),
    "holes-labels-4d": ("labels", "uint8", "holes", "4d"),
    "signed-zeros-float32": ("image", "float32", "edge-case"),
    "zeros-uint8": ("mask", "uint8", "edge-case"),
    "equal-components-uint8": ("labels", "uint8", "components"),
    "sparse-points-uint8": ("labels", "uint8", "components", "distance"),
}


def builder(name: str):
    """Register a builder of input ``name`` (written as ``<name>.nii.gz``)."""

    def register(build: Callable[[Path], None]):
        BUILDERS[name] = (" ".join((build.__doc__ or "").split()), build)
        return build

    return register


def oblique_affine() -> np.ndarray:
    """1.5 x 1.2 x 2 mm voxels, rotated 0.3 rad about z and 0.1 rad about x."""
    cz, sz, cx, sx = np.cos(0.3), np.sin(0.3), np.cos(0.1), np.sin(0.1)
    rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    a = np.eye(4)
    a[:3, :3] = rz @ rx @ np.diag([1.5, 1.2, 2.0])
    a[:3, 3] = [-24.0, -30.0, -20.0]
    return a


AFFINE = oblique_affine()


def save(data, target: Path, affine=AFFINE, slope=None, inter=None, descrip=None, qform=1, sform=1):
    import nibabel as nib

    img = nib.Nifti1Image(np.asarray(data), affine)
    h = img.header
    h.set_xyzt_units("mm", "sec")
    if qform:
        h.set_qform(affine, code=qform)
    else:
        h.set_qform(None, code=0)
    if sform:
        h.set_sform(affine, code=sform)
    else:
        h.set_sform(None, code=0)
    if slope is not None:
        h.set_slope_inter(slope, inter)
    if descrip is not None:
        h["descrip"] = descrip
    nib.save(img, target)


def _grid(shape=SHAPE):
    return np.meshgrid(*(np.arange(n, dtype=np.float64) for n in shape), indexing="ij")


def _radius():
    i, j, k = _grid()
    c = np.array(SHAPE) / 2 - 0.5
    return (
        i,
        j,
        k,
        np.sqrt(((i - c[0]) / 14) ** 2 + ((j - c[1]) / 18) ** 2 + ((k - c[2]) / 12) ** 2),
    )


def head(seed: int = 1) -> np.ndarray:
    """A head-like phantom: background noise, a skull shell, CSF, GM, WM, a bias field and
    Rician-like noise; every value >= 0."""
    rng = np.random.default_rng(seed)
    i, j, k, r = _radius()
    out = np.where(r < 1.0, 30.0, 0.0)
    out = np.where(r < 0.92, 70.0, out)
    out = np.where(r < 0.7 + 0.08 * np.sin(i / 3) * np.cos(j / 4), 110.0, out)
    out = np.where((r >= 1.0) & (r < 1.12), 160.0, out)
    bias = 1.0 + 0.15 * (i / SHAPE[0]) - 0.1 * (k / SHAPE[2])
    noisy = np.abs(out * bias + rng.normal(0, 4.0, SHAPE) + 1j * rng.normal(0, 4.0, SHAPE))
    return noisy.astype(np.float32)


def brain_mask() -> np.ndarray:
    return (_radius()[3] < 0.95).astype(np.uint8)


@builder("head-float32")
def _(t):
    """float32 head-like phantom on an oblique 1.5 x 1.2 x 2 mm grid, with a descrip."""
    save(head(1), t, descrip=DESCRIP)


@builder("head-int16-scaled")
def _(t):
    """The phantom as int16 with scl_slope 0.37 and scl_inter 5 (ITK scales in float32)."""
    stored = np.clip(np.round((head(2) - 5.0) / 0.37), -32768, 32767).astype(np.int16)
    save(stored, t, slope=0.37, inter=5.0)


@builder("head-outliers")
def _(t):
    """The phantom with 40 hot voxels (1e4 to 1e6), 40 negative ones, a NaN and a -inf."""
    rng = np.random.default_rng(3)
    flat = head(3).reshape(-1, order="F")
    idx = rng.choice(flat.size, 82, replace=False)
    flat[idx[:40]] = rng.uniform(1e4, 1e6, 40).astype(np.float32)
    flat[idx[40:80]] = -rng.uniform(1, 500, 40).astype(np.float32)
    flat[idx[80]] = np.nan
    flat[idx[81]] = -np.inf
    save(flat.reshape(SHAPE, order="F"), t)


@builder("head-first-voxel-max")
def _(t):
    """The phantom with its brightest voxel (5000) first in memory."""
    d = head(4)
    d[0, 0, 0] = 5000.0
    save(d, t)


@builder("head-posinf")
def _(t):
    """The phantom with one +inf voxel."""
    d = head(5)
    d[10, 10, 10] = np.inf
    save(d, t)


@builder("operand-zeros")
def _(t):
    """Second operand: 30 % zeros, values of ±1e-9 and -0.0, negative and positive values."""
    rng = np.random.default_rng(6)
    d = rng.normal(0, 20, SHAPE).astype(np.float32)
    u = rng.uniform(size=SHAPE)
    d[u < 0.3] = 0.0
    d[(u >= 0.3) & (u < 0.32)] = 1e-9
    d[(u >= 0.32) & (u < 0.33)] = -1e-9
    d[(u >= 0.33) & (u < 0.34)] = -0.0
    save(d, t)


@builder("operand-larger")
def _(t):
    """A second operand 3 voxels larger on each axis, on another grid."""
    rng = np.random.default_rng(7)
    shape = tuple(n + 3 for n in SHAPE)
    save(rng.uniform(0.5, 2.0, shape).astype(np.float32), t, affine=np.diag([2.0, 2, 2, 1]))


@builder("constant")
def _(t):
    """A constant image (42)."""
    save(np.full(SHAPE, 42.0, np.float32), t)


@builder("int32-large")
def _(t):
    """int32 values up to 2^30 (rounded when read as float)."""
    rng = np.random.default_rng(8)
    save(rng.integers(-(2**30), 2**30, SHAPE, dtype=np.int32), t)


@builder("series-4d")
def _(t):
    """A 4D float32 series (16 x 20 x 14 x 5, TR 2 s)."""
    import nibabel as nib

    rng = np.random.default_rng(9)
    img = nib.Nifti1Image(rng.uniform(0, 100, (16, 20, 14, 5)).astype(np.float32), AFFINE)
    img.header.set_xyzt_units("mm", "sec")
    img.header.set_zooms((*img.header.get_zooms()[:3], 2.0))
    img.header.set_qform(AFFINE, code=1)
    img.header.set_sform(AFFINE, code=1)
    nib.save(img, t)


@builder("slice-2d")
def _(t):
    """A 2D float32 image (32 x 40)."""
    save(head(10)[:, :, 14], t, affine=np.diag([1.5, 1.2, 1.0, 1.0]))


@builder("negative-pixdim-qform")
def _(t):
    """qform only, with a negative pixdim[1] (patched into the header bytes: nibabel refuses
    to write it)."""
    import gzip

    import nibabel as nib

    img = nib.Nifti1Image(head(11), np.diag([2.0, 2.0, 2.0, 1.0]))
    img.header.set_qform(np.diag([2.0, 2.0, 2.0, 1.0]), code=1)
    img.header.set_sform(None, code=0)
    img.header.set_slope_inter(1.0, 0.0)
    img.header["vox_offset"] = 352
    raw = bytearray(img.header.binaryblock)
    # pixdim[1] is the float32 at byte 80 (pixdim starts at 76).
    raw[80:84] = np.array([-2.0], dtype=img.header.endianness + "f4").tobytes()
    data = np.asfortranarray(head(11)).tobytes(order="F")
    # mtime 0 and no file name, as nibabel writes, so the file's bytes do not change between runs.
    with open(t, "wb") as out, gzip.GzipFile(filename="", mode="wb", fileobj=out, mtime=0) as f:
        f.write(bytes(raw) + b"\0" * 4 + data)


@builder("las-sform-only")
def _(t):
    """sform only (code 2), LAS orientation with an offset."""
    a = np.diag([-1.5, 1.5, 2.0, 1.0])
    a[:3, 3] = [30.0, -25.0, 4.0]
    save(head(12), t, affine=a, qform=0, sform=2)


@builder("brain-uint8")
def _(t):
    """A binary brain mask (uint8) on the phantom's grid."""
    save(brain_mask(), t)


@builder("fractional-float32")
def _(t):
    """A float mask with values 0, 0.3, 0.6, 0.999, 1, 1.7 and 2 inside the brain."""
    rng = np.random.default_rng(13)
    values = np.array([0, 0.3, 0.6, 0.999, 1.0, 1.7, 2.0], np.float32)
    save((values[rng.integers(0, len(values), SHAPE)] * brain_mask()).astype(np.float32), t)


@builder("tissues-int16")
def _(t):
    """Three-tissue labels (1 CSF, 2 GM, 3 WM)."""
    i, j, _k, r = _radius()
    lab = np.where(r < 1.0, 1, 0)
    lab = np.where(r < 0.92, 2, lab)
    lab = np.where(r < 0.7 + 0.08 * np.sin(i / 3) * np.cos(j / 4), 3, lab)
    save(lab.astype(np.int16), t)


@builder("gm-probseg")
def _(t):
    """A probability map in [0, 1] with many exact 0, 0.5 and 1 values."""
    rng = np.random.default_rng(14)
    r = _radius()[3]
    p = np.clip(np.clip(1.0 - np.abs(r - 0.8) / 0.25, 0.0, 1.0) + rng.normal(0, 0.05, SHAPE), 0, 1)
    u = rng.uniform(size=SHAPE)
    p[u < 0.05] = 0.5
    p[(u >= 0.05) & (u < 0.08)] = 1.0
    save(p.astype(np.float32), t)


@builder("components-uint8")
def _(t):
    """Binary components of 1, 8, 27, 125 and 343 voxels; blocks touching at an edge and at a
    corner; one on the border."""
    d = np.zeros(SHAPE, np.uint8)
    d[2, 2, 2] = 1
    d[5:7, 2:4, 2:4] = 1
    d[10:13, 2:5, 2:5] = 1
    d[2:7, 10:15, 10:15] = 1
    d[15:22, 20:27, 10:17] = 1
    d[25:28, 5:8, 5:8] = 1
    d[28:31, 8:11, 5:8] = 1
    d[25:27, 30:32, 20:22] = 1
    d[27:29, 32:34, 22:24] = 1
    d[0:3, 35:40, 0:4] = 1
    save(d, t)


@builder("holes-uint8")
def _(t):
    """A binary object with enclosed holes of 1, 8 and 64 voxels, an open cavity, and a hole on
    the image border."""
    d = np.zeros(SHAPE, np.uint8)
    d[4:28, 4:36, 4:24] = 1
    d[8, 8, 8] = 0
    d[12:14, 12:14, 12:14] = 0
    d[18:22, 20:24, 14:18] = 0
    d[24:28, 28:32, 10:14] = 0
    d[0:4, 0:2, 0:28] = 1
    d[1:3, 0:1, 10:12] = 0
    save(d, t)


@builder("thin-3-slices")
def _(t):
    """Three slices of the phantom (32 x 40 x 3): too thin for ITK's recursive Gaussian filters
    along z (they need four voxels)."""
    save(np.ascontiguousarray(head(15)[:, :, 12:15]), t)


@builder("tiny-4")
def _(t):
    """A 4 x 4 x 4 corner of the phantom, the smallest image the recursive filters accept,
    with 1 mm voxels."""
    save(np.ascontiguousarray(head(16)[10:14, 12:16, 8:12]), t, affine=np.eye(4))


@builder("hole-first-slice-uint8")
def _(t):
    """A binary object (20 x 20 x 12) with a background pocket that touches the first slice:
    FillHoles' ``holeparam ≤ 1`` branch reads outside the image's memory for it."""
    d = np.zeros((20, 20, 12), np.uint8)
    d[2:18, 2:18, 0:10] = 1
    d[8:11, 8:11, 0:3] = 0
    save(d, t, affine=np.eye(4))


@builder("holes-labels-4d")
def _(t):
    """A 4D mask (12 x 12 x 10 x 6, TR 2 s) whose holes are closed only across time."""
    import nibabel as nib

    d = np.zeros((12, 12, 10, 6), np.uint8)
    d[2:10, 2:10, 2:8, 1:5] = 1
    d[5, 5, 4, 2] = 0
    d[4:6, 6:8, 3:5, 2:4] = 0
    img = nib.Nifti1Image(d, AFFINE)
    img.header.set_xyzt_units("mm", "sec")
    img.header.set_zooms((*img.header.get_zooms()[:3], 2.0))
    img.header.set_qform(AFFINE, code=1)
    img.header.set_sform(AFFINE, code=1)
    nib.save(img, t)


@builder("signed-zeros-float32")
def _(t):
    """A float image of -0.0, +0.0, -1 and -2 in random order: grayscale maxima are zero with
    both signs in the neighbourhood."""
    rng = np.random.default_rng(17)
    values = np.array([-0.0, 0.0, -1.0, -2.0], np.float32)
    save(values[rng.integers(0, 4, (14, 12, 10))], t, affine=np.eye(4))


@builder("zeros-uint8")
def _(t):
    """An empty mask (uint8 zeros, 20 x 18 x 12)."""
    save(np.zeros((20, 18, 12), np.uint8), t, affine=np.diag([1.5, 1.2, 2.0, 1.0]))


@builder("equal-components-uint8")
def _(t):
    """Two components of 27 voxels (the largest, tied) and one of 8, on a 1.5 x 1 x 2.5 mm
    grid."""
    d = np.zeros((16, 14, 10), np.uint8)
    d[1:4, 1:4, 1:4] = 1
    d[8:11, 6:9, 4:7] = 1
    d[13:15, 11:13, 7:9] = 1
    save(d, t, affine=np.diag([1.5, 1.0, 2.5, 1.0]))


@builder("sparse-points-uint8")
def _(t):
    """About 0.3 % of voxels set, at random, on an anisotropic 0.7 x 1.3 x 2.9 mm grid: where
    Danielsson's propagation is not exactly Euclidean."""
    rng = np.random.default_rng(19)
    d = (rng.uniform(size=(40, 37, 23)) < 0.003).astype(np.uint8)
    save(d, t, affine=np.diag([0.7, 1.3, 2.9, 1.0]))


# ------------------------------------------------------------------------------------------------
# Build, check, catalog


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def toml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build_all(out: Path):
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    entries = []
    for name, (desc, build) in BUILDERS.items():
        target = out / f"{name}.nii.gz"
        build(target)
        tags = ("ants-filters", "synthetic", *TAGS[name])
        entries.append((f"{name}.nii.gz", sha256(target), target.stat().st_size, tags, desc))
    return entries


def check() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp) / "ants-filters"
        build_all(fresh)
        names = {p.name for p in fresh.iterdir()}
        old = {p.name for p in OUT.iterdir()}
        problems = [f"only in one side: {n}" for n in sorted(names ^ old)]
        problems += [
            f"content differs: {n}"
            for n in sorted(names & old)
            if gzip.decompress((fresh / n).read_bytes()) != gzip.decompress((OUT / n).read_bytes())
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
        "# Generated by generators/ants_filters_synthetic.py; do not edit by hand.",
        "[collection]",
        'id = "synthetic-ants-filters"',
        'title = "Synthetic cases for the ANTs image filters"',
        'licence = "CC0-1.0"',
        'source_url = "https://github.com/karellopez/larmorx-testdata/blob/main/generators/ants_filters_synthetic.py"',
        f'version = "nibabel {nib.__version__}, numpy {np.__version__}"',
        'description = "A head-like phantom in several types and geometries, with outliers and non-finite values; masks, probability maps, labels with components and holes; operands for the arithmetic; 2D and 4D images; for validating ports of ImageMath, ThresholdImage, MultiplyImages and the ITK filters behind them."',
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
