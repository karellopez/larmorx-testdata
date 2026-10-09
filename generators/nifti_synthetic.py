"""Generate the synthetic NIfTI edge cases in ``data/synthetic/nifti/``.

Every case is a small image (a few hundred voxels) that isolates one behaviour of NIfTI
readers and writers: data types and byte orders, versions and file layouts, qform/sform
combinations, scaling, shapes, header fields, the fixes nibabel applies when reading, and
malformed files. Files are written with nibabel and, where nibabel cannot produce a case,
patched at the byte level. The output is deterministic (fixed content, no timestamps).

Run from the repository root, then regenerate the index::

    python generators/nifti_synthetic.py
    python -m larmorx_testdata index

``--check`` regenerates into a temporary directory and compares with the committed files.

It rewrites ``catalog/synthetic-nifti.toml`` with the hash, size, tags and description of
every file.
"""

from __future__ import annotations

import gzip
import hashlib
import io
import shutil
import struct
import sys
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

import nibabel as nib
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "synthetic" / "nifti"
CATALOG = ROOT / "catalog" / "synthetic-nifti.toml"
PREFIX = "synthetic/nifti"

SHAPE = (5, 6, 7)

# Offsets of NIfTI-1 / NIfTI-2 header fields: (offset, struct format without byte order).
V1 = {
    "sizeof_hdr": (0, "i"),
    "dim": (40, "8h"),
    "datatype": (70, "h"),
    "bitpix": (72, "h"),
    "pixdim": (76, "8f"),
    "vox_offset": (108, "f"),
    "scl_slope": (112, "f"),
    "scl_inter": (116, "f"),
    "qform_code": (252, "h"),
    "sform_code": (254, "h"),
    "quatern_b": (256, "f"),
    "quatern_c": (260, "f"),
    "quatern_d": (264, "f"),
    "magic": (344, "4s"),
    "glmin": (144, "i"),
}
V2 = {
    "sizeof_hdr": (0, "i"),
    "magic": (4, "4s"),
    "datatype": (12, "h"),
    "dim": (16, "8q"),
    "pixdim": (104, "8d"),
    "vox_offset": (168, "q"),
    "scl_slope": (176, "d"),
    "scl_inter": (184, "d"),
    "qform_code": (344, "i"),
    "sform_code": (348, "i"),
}


@dataclass
class Case:
    """One generated file (plus its companion for header/image pairs)."""

    path: str  # relative to OUT
    tags: tuple[str, ...]
    description: str
    build: Callable[[Path], None]
    companions: tuple[str, ...] = ()  # other files the build writes (e.g. the .img of a pair)
    extra_tags: dict[str, tuple[str, ...]] = field(default_factory=dict)


CASES: list[Case] = []


def case(path: str, *tags: str, companions: tuple[str, ...] = ()):
    def register(build: Callable[[Path], None]) -> Callable[[Path], None]:
        doc = (build.__doc__ or "").strip()
        CASES.append(Case(path, ("nifti", "synthetic", *tags), doc, build, companions))
        return build

    return register


# ------------------------------------------------------------------------------------------------
# Helpers


def rng(seed: int) -> np.random.Generator:
    return np.random.default_rng(seed)


def values(dtype: np.dtype, shape=SHAPE, seed: int = 0) -> np.ndarray:
    """Deterministic values covering the type's range, including its extremes."""
    dtype = np.dtype(dtype)
    n = int(np.prod(shape))
    r = rng(seed)
    if dtype.kind in "iu":
        info = np.iinfo(dtype)
        out = r.integers(info.min, info.max, size=n, dtype=dtype, endpoint=True)
        special = [info.min, info.max]
    elif dtype.kind == "f":
        out = (r.standard_normal(n) * 1000).astype(dtype)
        info = np.finfo(dtype)
        special = [info.min, info.max, info.tiny, -0.0, np.nan, np.inf, -np.inf]
    elif dtype.kind == "c":
        part = np.dtype(f"f{dtype.itemsize // 2}")
        out = (r.standard_normal(n).astype(part) + 1j * r.standard_normal(n).astype(part)).astype(
            dtype
        )
        special = [complex(np.nan, 1), complex(-0.0, np.inf)]
    else:
        raise ValueError(dtype)
    k = min(n, len(special))
    out[:k] = special[:k]
    return out.reshape(shape, order="F")


def rotation(ax: float, ay: float, az: float) -> np.ndarray:
    cx, sx, cy, sy, cz, sz = np.cos(ax), np.sin(ax), np.cos(ay), np.sin(ay), np.cos(az), np.sin(az)
    rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return rz @ ry @ rx


def affine(linear: np.ndarray, translation=(-40.5, 30.25, -12.0)) -> np.ndarray:
    out = np.eye(4)
    out[:3, :3] = linear
    out[:3, 3] = translation
    return out


ZOOMS = np.diag([2.0, 2.5, 3.0])
OBLIQUE = affine(rotation(0.2, -0.15, 0.3) @ ZOOMS)


def image(data, aff=None, *, version: int = 1, endian: str = "<", pair: bool = False):
    """A nibabel image of the requested version, byte order and kind."""
    klass = {
        (1, False): nib.Nifti1Image,
        (1, True): nib.Nifti1Pair,
        (2, False): nib.Nifti2Image,
        (2, True): nib.Nifti2Pair,
    }[(version, pair)]
    header = klass.header_class(endianness=endian)
    header.set_data_dtype(np.asarray(data).dtype)
    return klass(data, ZOOMS_AFFINE if aff is None else aff, header)


ZOOMS_AFFINE = affine(ZOOMS)


def save(img, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    nib.save(img, path)


def _read(path: Path) -> bytes:
    raw = path.read_bytes()
    return gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw


def _write(path: Path, content: bytes, gz: bool) -> None:
    if gz:
        buf = io.BytesIO()
        with gzip.GzipFile(filename="", mode="wb", fileobj=buf, mtime=0, compresslevel=6) as f:
            f.write(content)
        path.write_bytes(buf.getvalue())
    else:
        path.write_bytes(content)


def patch(path: Path, **fields) -> None:
    """Overwrite header fields of an existing file in place (keeping its compression)."""
    raw = path.read_bytes()
    gz = raw[:2] == b"\x1f\x8b"
    content = bytearray(gzip.decompress(raw) if gz else raw)
    order = "<" if struct.unpack("<i", content[:4])[0] in (348, 540) else ">"
    layout = V1 if struct.unpack(order + "i", content[:4])[0] == 348 else V2
    for name, value in fields.items():
        offset, fmt = layout[name]
        if isinstance(value, (list, tuple)):
            struct.pack_into(order + fmt, content, offset, *value)
        else:
            struct.pack_into(order + fmt, content, offset, value)
    _write(path, bytes(content), gz)


def header_field(path: Path, name: str):
    content = _read(path)
    order = "<" if struct.unpack("<i", content[:4])[0] in (348, 540) else ">"
    layout = V1 if struct.unpack(order + "i", content[:4])[0] == 348 else V2
    offset, fmt = layout[name]
    out = struct.unpack_from(order + fmt, content, offset)
    return out if len(out) > 1 else out[0]


# ------------------------------------------------------------------------------------------------
# Data types and byte orders

SUPPORTED = [
    "uint8",
    "int8",
    "uint16",
    "int16",
    "uint32",
    "int32",
    "uint64",
    "int64",
    "float32",
    "float64",
    "complex64",
    "complex128",
]

for _dt in SUPPORTED:
    for _endian, _name in (("<", "le"), (">", "be")):

        def _build(out: Path, dt=_dt, endian=_endian) -> None:
            save(image(values(dt, seed=SUPPORTED.index(dt)), endian=endian), out)

        _build.__doc__ = (
            f"{_dt} data in {'little' if _endian == '<' else 'big'}-endian byte order, covering the type's extremes"
            + (" and NaN/±inf/-0.0" if _dt[0] in "fc" else "")
        )
        case(f"dtypes/{_dt}-{_name}.nii", "dtype", f"dtype-{_dt}", f"endian-{_name}")(_build)


@case("dtypes/rgb24.nii", "dtype", "unsupported")
def _rgb24(out: Path) -> None:
    """RGB24 (datatype 128): supported by nibabel, not (yet) by larmorx."""
    data = np.zeros(SHAPE, dtype=[("R", "u1"), ("G", "u1"), ("B", "u1")])
    data["R"] = values("uint8")
    save(image(data), out)


@case("dtypes/rgba32.nii", "dtype", "unsupported")
def _rgba32(out: Path) -> None:
    """RGBA32 (datatype 2304): supported by nibabel, not (yet) by larmorx."""
    data = np.zeros(SHAPE, dtype=[("R", "u1"), ("G", "u1"), ("B", "u1"), ("A", "u1")])
    data["G"] = values("uint8", seed=3)
    save(image(data), out)


# ------------------------------------------------------------------------------------------------
# Versions and file layouts

for _v in (1, 2):
    for _layout, _suffix, _pair in (
        ("single", "nii", False),
        ("single-gz", "nii.gz", False),
        ("pair", "hdr", True),
        ("pair-gz", "hdr.gz", True),
    ):
        _companion = ("img.gz" if _suffix.endswith("gz") else "img") if _pair else None

        def _build(out: Path, v=_v, pair=_pair) -> None:
            save(image(values("float32", seed=11), OBLIQUE, version=v, pair=pair), out)

        _build.__doc__ = f"NIfTI-{_v} {'header/image pair' if _pair else 'single file'}{', gzipped' if _suffix.endswith('gz') else ''}, oblique float32"
        case(
            f"layouts/nifti{_v}-{_layout}.{_suffix}",
            "layout",
            f"version-{_v}",
            companions=(f"layouts/nifti{_v}-{_layout}.{_companion}",) if _pair else (),
        )(_build)


@case("layouts/uppercase.HDR", "layout", companions=("layouts/uppercase.IMG",))
def _uppercase(out: Path) -> None:
    """Pair with upper-case extensions (.HDR/.IMG)."""
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name("tmp_uppercase.hdr")
    save(image(values("int16", seed=12), pair=True), tmp)
    tmp.rename(out)
    tmp.with_suffix(".img").rename(out.with_suffix(".IMG"))


@case("layouts/big-endian-nifti2.nii.gz", "layout", "version-2", "endian-be")
def _be_nifti2(out: Path) -> None:
    """Big-endian NIfTI-2, gzipped."""
    save(image(values("int32", seed=13), OBLIQUE, version=2, endian=">"), out)


@case("layouts/gzip-content-named-nii.nii", "layout", "divergence")
def _gz_named_nii(out: Path) -> None:
    """A gzipped file named .nii: larmorx detects gzip from the content, nibabel from the name."""
    tmp = out.with_name("tmp.nii.gz")
    save(image(values("int16", seed=14)), tmp)
    tmp.rename(out)


@case("layouts/plain-content-named-gz.nii.gz", "layout", "divergence")
def _plain_named_gz(out: Path) -> None:
    """An uncompressed file named .nii.gz: larmorx reads it, nibabel does not."""
    tmp = out.with_name("tmp.nii")
    save(image(values("int16", seed=15)), tmp)
    tmp.rename(out)


# ------------------------------------------------------------------------------------------------
# Orientation: qform / sform combinations


def _xform(out: Path, *, q=None, qcode=0, s=None, scode=0, data_seed=20) -> None:
    img = image(values("float32", seed=data_seed))
    hdr = img.header
    hdr.set_qform(q if q is not None else ZOOMS_AFFINE, code=qcode)
    hdr.set_sform(s if s is not None else ZOOMS_AFFINE, code=scode)
    save(nib.Nifti1Image(img.dataobj, None, hdr), out)


@case("orientation/qform-only.nii", "orientation", "qform")
def _q_only(out: Path) -> None:
    """Oblique qform (code 1), sform code 0: the qform is the affine."""
    _xform(out, q=OBLIQUE, qcode=1, s=np.eye(4) * 7, scode=0)


@case("orientation/sform-only.nii", "orientation", "sform")
def _s_only(out: Path) -> None:
    """Oblique sform (code 4, MNI), qform code 0: the sform is the affine."""
    _xform(out, s=OBLIQUE, scode=4, q=affine(np.eye(3) * 9), qcode=0)


@case("orientation/both-different.nii", "orientation", "qform", "sform")
def _both_diff(out: Path) -> None:
    """qform (code 1) and sform (code 2) disagree: the sform wins."""
    _xform(out, q=OBLIQUE, qcode=1, s=affine(np.diag([1.0, 1.0, 1.0]), (1, 2, 3)), scode=2)


@case("orientation/neither.nii", "orientation", "base-affine")
def _neither(out: Path) -> None:
    """qform and sform codes 0: the affine comes from pixdim (centred, x flipped)."""
    _xform(out, q=OBLIQUE, qcode=0, s=OBLIQUE, scode=0)


for _code in (1, 2, 3, 4, 5):

    def _build(out: Path, code=_code) -> None:
        _xform(out, q=OBLIQUE, qcode=code, s=OBLIQUE, scode=code)

    _build.__doc__ = f"qform and sform with code {_code}"
    case(f"orientation/xform-code-{_code}.nii", "orientation", "xform-code")(_build)


_ORIENT = {
    "RAS": np.eye(3),
    "LAS": np.diag([-1.0, 1, 1]),
    "LPS": np.diag([-1.0, -1, 1]),
    "LPI": np.diag([-1.0, -1, -1]),
    "PSL": np.array([[0, 0, -1.0], [-1, 0, 0], [0, 1, 0]]),
    "ASR": np.array([[0, 0, 1.0], [1, 0, 0], [0, 1, 0]]),
    "SLP": np.array([[0, -1.0, 0], [0, 0, -1], [1, 0, 0]]),
}
for _name, _m in _ORIENT.items():

    def _build(out: Path, m=_m) -> None:
        aff = affine(m @ ZOOMS, (10.0, -20.0, 30.0))
        _xform(out, q=aff, qcode=1, s=aff, scode=1)

    _build.__doc__ = (
        f"Axis-aligned {_name} orientation in both qform and sform (anisotropic voxels)"
    )
    case(f"orientation/axes-{_name}.nii", "orientation", "qform", "sform")(_build)


@case("orientation/left-handed-qform.nii", "orientation", "qform", "qfac")
def _left_handed(out: Path) -> None:
    """Oblique left-handed (radiological) qform only: qfac = -1."""
    m = OBLIQUE.copy()
    m[:3, 0] *= -1
    _xform(out, q=m, qcode=1)


@case("orientation/sheared-sform.nii", "orientation", "sform", "shear")
def _shear(out: Path) -> None:
    """Sheared (non-orthogonal) sform with code 2; the qform keeps the closest rotation."""
    m = OBLIQUE.copy()
    m[0, 1] += 0.4
    _xform(out, q=m, qcode=1, s=m, scode=2)


@case("orientation/half-turn-qform.nii", "orientation", "qform", "quaternion")
def _half_turn(out: Path) -> None:
    """qform rotated 180° about z (w = 0, the common LPS-to-RAS quaternion)."""
    _xform(out, q=affine(np.diag([-1.0, -1, 1]) @ ZOOMS), qcode=1)


@case("orientation/quaternion-w2-below-threshold.nii", "orientation", "qform", "quaternion")
def _w2_small(out: Path) -> None:
    """|1 - b² - c² - d²| below 3·eps(float32): nibabel sets w = 0."""
    _xform(out, q=OBLIQUE, qcode=1)
    b, c = 0.6, 0.0
    d = float(np.float32(np.sqrt(1 - b * b - 1.0e-7)))
    patch(out, quatern_b=b, quatern_c=c, quatern_d=d)


@case("orientation/quaternion-w2-above-threshold.nii", "orientation", "qform", "quaternion")
def _w2_large(out: Path) -> None:
    """1 - b² - c² - d² just above the threshold: w = sqrt(w2), small but not zero."""
    _xform(out, q=OBLIQUE, qcode=1)
    patch(out, quatern_b=0.6, quatern_c=0.0, quatern_d=float(np.float32(np.sqrt(1 - 0.36 - 4e-6))))


@case("orientation/quaternion-not-unit.nii", "orientation", "qform", "quaternion", "malformed")
def _w2_negative(out: Path) -> None:
    """b² + c² + d² > 1 beyond the threshold: the qform is invalid (nibabel raises)."""
    _xform(out, q=OBLIQUE, qcode=1)
    patch(out, quatern_b=0.8, quatern_c=0.7, quatern_d=0.1)


@case("orientation/invalid-xform-codes.nii", "orientation", "fix")
def _bad_codes(out: Path) -> None:
    """qform_code 9 and sform_code -1: fixed to 0 on load, so the base affine is used."""
    _xform(out, q=OBLIQUE, qcode=1, s=OBLIQUE, scode=1)
    patch(out, qform_code=9, sform_code=-1)


# ------------------------------------------------------------------------------------------------
# Scaling


def _scaled(out: Path, dtype: str, slope: float, inter: float, seed: int = 30) -> None:
    save(image(values(dtype, seed=seed)), out)
    patch(out, scl_slope=slope, scl_inter=inter)


for _name, _dt, _slope, _inter, _doc in [
    ("int16-slope2", "int16", 2.0, 0.0, "int16 × 2"),
    ("int16-inter5", "int16", 1.0, 5.0, "int16 + 5 (slope 1)"),
    ("int16-slope-inter", "int16", 0.5, -3.25, "int16 × 0.5 − 3.25"),
    ("uint8-negative-slope", "uint8", -0.125, 100.0, "uint8 × −0.125 + 100"),
    ("int32-small-slope", "int32", 1e-6, 0.0, "int32 × 1e-6"),
    ("float32-slope", "float32", 3.0, 0.5, "float32 data scaled (−0.0 and NaN included)"),
    (
        "float64-inter-zero",
        "float64",
        2.0,
        0.0,
        "float64 × 2 with intercept 0 (−0.0 must stay −0.0)",
    ),
    ("slope-zero", "int16", 0.0, 7.0, "slope 0: no scaling"),
    ("slope-nan", "int16", float("nan"), float("nan"), "slope NaN: no scaling"),
    ("slope-inf", "int16", float("inf"), 0.0, "slope +inf: no scaling"),
    (
        "slope-one-inter-nan",
        "int16",
        1.0,
        float("nan"),
        "valid slope, NaN intercept (nibabel raises)",
    ),
    ("complex64-slope", "complex64", 2.0, 1.0, "complex64 × 2 + 1"),
    ("uint64-slope", "uint64", 0.5, 0.0, "uint64 × 0.5 (64-bit integers through float64)"),
]:

    def _build(out: Path, dt=_dt, slope=_slope, inter=_inter) -> None:
        _scaled(out, dt, slope, inter)

    _build.__doc__ = f"Scaling: {_doc}"
    case(f"scaling/{_name}.nii", "scaling")(_build)


@case("scaling/int16-slope-big-endian.nii.gz", "scaling", "endian-be")
def _scaled_be(out: Path) -> None:
    """Scaled big-endian int16, gzipped."""
    save(image(values("int16", seed=31), endian=">"), out)
    patch(out, scl_slope=0.25, scl_inter=-1.0)


@case("scaling/nifti2-slope.nii", "scaling", "version-2")
def _scaled_v2(out: Path) -> None:
    """NIfTI-2 with float64 scale factors that float32 cannot hold exactly."""
    save(image(values("int16", seed=32), version=2), out)
    patch(out, scl_slope=0.1, scl_inter=1.0 / 3.0)


# ------------------------------------------------------------------------------------------------
# Shapes


def _shape_case(
    out: Path,
    shape,
    *,
    version: int = 1,
    dtype="float32",
    seed: int = 40,
    units=None,
    tr=None,
    intent=None,
) -> None:
    img = image(values(dtype, shape=shape, seed=seed), version=version)
    if units:
        img.header.set_xyzt_units(*units)
    if tr is not None:
        zooms = list(img.header.get_zooms())
        zooms[3] = tr
        img.header.set_zooms(zooms)
    if intent:
        img.header.set_intent(*intent)
    save(img, out)


for _name, _shape in [
    ("1d", (17,)),
    ("2d", (5, 6)),
    ("3d-singleton", (64, 64, 1)),
    ("4d-one-volume", (4, 5, 6, 1)),
    ("6d", (2, 3, 2, 2, 1, 2)),
    ("7d", (2, 2, 2, 2, 2, 2, 2)),
]:

    def _build(out: Path, shape=_shape) -> None:
        _shape_case(out, shape)

    _build.__doc__ = f"Shape {_shape}"
    case(f"shapes/{_name}.nii", "shape")(_build)


@case("shapes/4d-bold-like.nii.gz", "shape", "4d")
def _bold_like(out: Path) -> None:
    """4D int16 series, 12 volumes, TR 2.5 s, units mm/s (a miniature BOLD run)."""
    _shape_case(out, (6, 7, 5, 12), dtype="int16", units=("mm", "sec"), tr=2.5)


@case("shapes/4d-tr-msec.nii", "shape", "4d")
def _tr_msec(out: Path) -> None:
    """4D with the time step in milliseconds (TR 800 ms)."""
    _shape_case(out, (4, 4, 3, 5), units=("mm", "msec"), tr=800.0)


@case("shapes/5d-vector.nii.gz", "shape", "5d")
def _vector(out: Path) -> None:
    """5D vector image (x, y, z, 1, 3) with intent VECTOR, like an ANTs displacement field."""
    _shape_case(out, (5, 6, 7, 1, 3), dtype="float32", intent=("vector",))


@case("shapes/empty.nii", "shape", "edge-case")
def _empty(out: Path) -> None:
    """A dimension of length 0 (no voxels)."""
    _shape_case(out, (4, 0, 3))


@case("shapes/freesurfer-large-vector.nii", "shape", "freesurfer")
def _fs_vector(out: Path) -> None:
    """FreeSurfer's long-vector convention: 40000 x 1 x 1 stored as dim[1] = -1, glmin = 40000."""
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        _shape_case(out, (40000, 1, 1), dtype="float32")


@case("shapes/freesurfer-ico7.nii", "shape", "freesurfer")
def _fs_ico7(out: Path) -> None:
    """FreeSurfer's ico7 convention: 163842 x 1 x 1 stored as 27307 x 1 x 6."""
    _shape_case(out, (163842, 1, 1), dtype="float32")


@case("shapes/nifti2-large-dim.nii.gz", "shape", "version-2")
def _v2_large(out: Path) -> None:
    """NIfTI-2 with a dimension (40000) that NIfTI-1's int16 cannot hold."""
    _shape_case(out, (40000, 2, 1), version=2, dtype="uint8")


# ------------------------------------------------------------------------------------------------
# Header fields, extensions and load-time fixes


@case("header/extensions.nii", "header", "extensions")
def _extensions(out: Path) -> None:
    """Three extensions: a comment, AFNI XML, and content needing padding."""
    img = image(values("int16", seed=50))
    img.header.extensions.append(nib.nifti1.Nifti1Extension("comment", b"larmorx test comment"))
    img.header.extensions.append(
        nib.nifti1.Nifti1Extension("afni", b"<?xml version='1.0' ?><AFNI_attributes/>")
    )
    img.header.extensions.append(nib.nifti1.Nifti1Extension(40, b"\x01\x02\x03"))
    save(img, out)


@case(
    "header/extensions-pair.hdr.gz",
    "header",
    "extensions",
    companions=("header/extensions-pair.img.gz",),
)
def _extensions_pair(out: Path) -> None:
    """Extensions in a gzipped header file (read to the end of the file)."""
    img = image(values("int16", seed=51), pair=True)
    img.header.extensions.append(nib.nifti1.Nifti1Extension("comment", b"pair comment"))
    save(img, out)


@case("header/text-and-units.nii", "header")
def _text(out: Path) -> None:
    """descrip, aux_file, intent name/params, units, cal_min/max and toffset set."""
    img = image(values("float32", seed=52, shape=(4, 4, 4, 3)))
    hdr = img.header
    hdr["descrip"] = b"FSL5.0 larmorx descrip \xc3\xa9"
    hdr["aux_file"] = b"aux.txt"
    hdr.set_intent("t test", (12.5,), name="tstat")
    hdr.set_xyzt_units("micron", "usec")
    hdr["cal_min"], hdr["cal_max"], hdr["toffset"] = -3.5, 99.0, 1.25
    save(img, out)


@case("header/slice-timing.nii.gz", "header", "slice-timing", "4d")
def _slices(out: Path) -> None:
    """dim_info (freq 1, phase 2, slice 3), slice_code alt+inc, slice_start/end, slice_duration."""
    img = image(values("int16", seed=53, shape=(4, 5, 6, 4)))
    hdr = img.header
    hdr.set_dim_info(freq=0, phase=1, slice=2)
    hdr.set_xyzt_units("mm", "sec")
    hdr["slice_code"] = 3
    hdr["slice_start"], hdr["slice_end"] = 0, 5
    hdr["slice_duration"] = 0.1
    save(img, out)


@case("header/vox-offset-gap.nii", "header")
def _gap(out: Path) -> None:
    """vox_offset 400 (beyond the minimum 352, not a multiple of 16): bytes before the data are skipped."""
    save(image(values("int16", seed=54)), out)
    content = bytearray(out.read_bytes())
    data = content[352:]
    content = content[:352] + b"\xaa" * 48 + data
    struct.pack_into("<f", content, 108, 400.0)
    out.write_bytes(bytes(content))


@case("header/fix-zero-pixdim.nii", "header", "fix")
def _zero_pixdim(out: Path) -> None:
    """pixdim[2] = 0: fixed to 1 on load."""
    save(image(values("float32", seed=55)), out)
    patch(out, pixdim=(1.0, 2.0, 0.0, 3.0, 1.0, 1.0, 1.0, 1.0), sform_code=0)


@case("header/fix-negative-pixdim.nii", "header", "fix")
def _neg_pixdim(out: Path) -> None:
    """Negative pixdim[1] and pixdim[3]: fixed to their absolute values on load."""
    save(image(values("float32", seed=56)), out)
    patch(out, pixdim=(1.0, -2.0, 2.5, -3.0, 1.0, 1.0, 1.0, 1.0), sform_code=0, qform_code=1)


@case("header/fix-qfac-zero.nii", "header", "fix", "qfac")
def _qfac(out: Path) -> None:
    """qfac (pixdim[0]) = 0: fixed to 1 on load."""
    _xform(out, q=OBLIQUE, qcode=1)
    pix = list(header_field(out, "pixdim"))
    pix[0] = 0.0
    patch(out, pixdim=tuple(pix))


@case("header/fix-bitpix.nii", "header", "fix")
def _bitpix(out: Path) -> None:
    """bitpix 8 for int16 data: fixed from the data type on load."""
    save(image(values("int16", seed=57)), out)
    patch(out, bitpix=8)


# ------------------------------------------------------------------------------------------------
# Malformed files: readers must fail cleanly (or agree on a recovery)


def _valid(out: Path, seed: int = 60) -> None:
    save(image(values("int16", seed=seed)), out)


@case("malformed/truncated-data.nii", "malformed")
def _trunc_data(out: Path) -> None:
    """The data stop 10 bytes short."""
    _valid(out)
    out.write_bytes(out.read_bytes()[:-10])


@case("malformed/truncated-header.nii", "malformed")
def _trunc_header(out: Path) -> None:
    """The file stops inside the header."""
    _valid(out)
    out.write_bytes(out.read_bytes()[:200])


@case("malformed/truncated-gzip.nii.gz", "malformed")
def _trunc_gz(out: Path) -> None:
    """A gzip stream cut in the middle."""
    save(image(values("float32", seed=61, shape=(20, 20, 20))), out)
    raw = out.read_bytes()
    out.write_bytes(raw[: len(raw) // 2])


@case("malformed/bad-magic.nii", "malformed")
def _bad_magic(out: Path) -> None:
    """Magic string 'xyz': not NIfTI."""
    _valid(out)
    patch(out, magic=b"xyz\x00")


@case("malformed/unknown-datatype.nii", "malformed")
def _bad_dtype(out: Path) -> None:
    """datatype code 999."""
    _valid(out)
    patch(out, datatype=999)


@case("malformed/float128-datatype.nii", "malformed", "unsupported")
def _f128(out: Path) -> None:
    """datatype 1536 (float128): defined by NIfTI, supported by neither reader here."""
    _valid(out)
    patch(out, datatype=1536, bitpix=128)


@case("malformed/vox-offset-too-small.nii", "malformed")
def _small_offset(out: Path) -> None:
    """Single file with vox_offset 300 (< 352)."""
    _valid(out)
    patch(out, vox_offset=300.0)


@case("malformed/vox-offset-zero.nii", "malformed", "divergence")
def _zero_offset(out: Path) -> None:
    """Single file with vox_offset 0: nibabel reads the header bytes as data; larmorx refuses."""
    _valid(out)
    patch(out, vox_offset=0.0)


@case("malformed/negative-dim.nii", "malformed")
def _neg_dim(out: Path) -> None:
    """dim[2] = -6."""
    _valid(out)
    patch(out, dim=(3, 5, -6, 7, 1, 1, 1, 1))


@case("malformed/ndim-8.nii", "malformed")
def _ndim8(out: Path) -> None:
    """dim[0] = 8 (more than NIfTI's 7 dimensions)."""
    _valid(out)
    patch(out, dim=(8, 5, 6, 7, 1, 1, 1, 1))


@case("malformed/extension-bad-size.nii", "malformed", "extensions")
def _bad_ext(out: Path) -> None:
    """An extension whose esize (4) is smaller than its own 8-byte header."""
    img = image(values("int16", seed=62))
    img.header.extensions.append(nib.nifti1.Nifti1Extension("comment", b"x" * 8))
    save(img, out)
    content = bytearray(out.read_bytes())
    struct.pack_into("<i", content, 352, 4)
    out.write_bytes(bytes(content))


@case("malformed/not-nifti.nii", "malformed")
def _garbage(out: Path) -> None:
    """400 bytes of text: not a NIfTI file at all."""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes((b"this is not an image " * 20)[:400])


# ------------------------------------------------------------------------------------------------


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def toml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build_all(out: Path) -> list[tuple[str, str, int, tuple[str, ...], str]]:
    """Generate every case under ``out``; return (path, sha256, size, tags, description)."""
    global OUT
    OUT = out
    if out.exists():
        shutil.rmtree(out)
    entries = []
    for c in CASES:
        target = out / c.path
        target.parent.mkdir(parents=True, exist_ok=True)
        c.build(target)
        for rel, extra in [(c.path, ()), *[(comp, ("pair-data",)) for comp in c.companions]]:
            p = out / rel
            if not p.exists():
                raise FileNotFoundError(f"{c.path}: expected {rel}")
            desc = c.description if not extra else f"Data file of {c.path}"
            entries.append((rel, sha256(p), p.stat().st_size, (*c.tags, *extra), desc))
    produced = {p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()}
    listed = {e[0] for e in entries}
    if produced != listed:
        raise RuntimeError(f"unlisted files: {sorted(produced - listed)}")
    return entries


def _same_content(a: Path, b: Path) -> bool:
    raw_a, raw_b = a.read_bytes(), b.read_bytes()
    if raw_a == raw_b:
        return True
    try:
        return _read(a) == _read(b)
    except (OSError, EOFError):  # e.g. the deliberately truncated gzip case
        return False


def check() -> int:
    """Regenerate into a temporary directory and compare with the committed files: decompressed
    content for gzip files (zlib builds may differ in compressed bytes), raw bytes otherwise."""
    import tempfile

    committed = ROOT / "data" / "synthetic" / "nifti"
    with tempfile.TemporaryDirectory() as tmp:
        build_all(Path(tmp) / "nifti")
        fresh = Path(tmp) / "nifti"
        names = {p.relative_to(fresh).as_posix() for p in fresh.rglob("*") if p.is_file()}
        old = {p.relative_to(committed).as_posix() for p in committed.rglob("*") if p.is_file()}
        problems = [f"only in one side: {n}" for n in sorted(names ^ old)]
        for name in sorted(names & old):
            if not _same_content(fresh / name, committed / name):
                problems.append(f"content differs: {name}")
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
    entries = build_all(ROOT / "data" / "synthetic" / "nifti")
    lines = [
        "# Generated by generators/nifti_synthetic.py; do not edit by hand.",
        "[collection]",
        'id = "synthetic-nifti"',
        'title = "Synthetic NIfTI edge cases"',
        'licence = "CC0-1.0"',
        'source_url = "https://github.com/karellopez/larmorx-testdata/blob/main/generators/nifti_synthetic.py"',
        f'version = "nibabel {nib.__version__}, numpy {np.__version__}"',
        'description = "Small generated images that each isolate one behaviour of NIfTI readers and writers: data types, byte orders, versions, layouts, qform/sform, scaling, shapes, header fields, load-time fixes and malformed files."',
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
