"""Extract file properties into ``catalog/index.json`` (needs nibabel and numpy).

The properties let tests select cases by what a file *is* (NIfTI version, byte order, data
type, orientation codes, scaling, ...) instead of by name. They are regenerated with
``python -m larmorx_testdata index`` whenever the catalog changes.

Fields stored in the header (codes, scale factors, ``vox_offset``) are read from the raw header
block, because nibabel resets some of them in the header of a loaded image. What nibabel makes
of the file (shape, data type, affine) comes from ``nibabel.load``. Every file gets an entry:
a property that cannot be determined is recorded as an error instead of stopping the run.
"""

from __future__ import annotations

import gzip
import json
import struct
from pathlib import Path
from typing import Any

from larmorx_testdata.catalog import REPO_ROOT, Catalog, FileEntry
from larmorx_testdata.fetch import get

NIFTI_SUFFIXES = (".nii", ".nii.gz", ".hdr", ".hdr.gz")
PAIR_DATA_SUFFIXES = (".img", ".img.gz")
MGH_SUFFIXES = (".mgh", ".mgz")
TRANSFORM_SUFFIXES = (".h5", ".mat", ".lta", ".x5", ".xfm", "_xfm.txt")
TEXT_SUFFIXES = (".md", ".txt", ".toml", "license")


def _head(path: Path, n: int) -> bytes:
    """The first ``n`` bytes of the file's content (decompressed if it is gzip, by magic)."""
    with path.open("rb") as raw:
        magic = raw.read(2)
    opener = gzip.open if magic == b"\x1f\x8b" else open
    with opener(path, "rb") as stream:
        return stream.read(n)


def _sizeof_hdr(head: bytes) -> tuple[int, str] | None:
    """(sizeof_hdr, byte order) from the first four bytes, or None if not NIfTI/Analyze."""
    if len(head) < 4:
        return None
    for order, fmt in (("little", "<i"), ("big", ">i")):
        (value,) = struct.unpack(fmt, head[:4])
        if value in (348, 540):
            return value, order
    return None


def _float_or_none(value: Any) -> float | None:
    value = float(value)
    return None if value != value else value  # NaN -> None (JSON has no NaN)


def _error(exc: Exception) -> str:
    return f"{type(exc).__name__}: {exc}"[:300]


def _stored_fields(head: bytes, sizeof_hdr: int) -> dict[str, Any]:
    """Header fields as stored on disk (no fixes, nothing reset)."""
    import nibabel as nib

    klass = nib.Nifti2Header if sizeof_hdr == 540 else nib.Nifti1Header
    hdr = klass(head[:sizeof_hdr], check=False)
    magic = bytes(hdr["magic"]).rstrip(b"\x00").decode("ascii", "replace")
    props: dict[str, Any] = {
        "magic": magic,
        "datatype_code": int(hdr["datatype"]),
        "qform_code": int(hdr["qform_code"]),
        "sform_code": int(hdr["sform_code"]),
        "qfac": float(hdr["pixdim"][0]),
        "scl_slope": _float_or_none(hdr["scl_slope"]),
        "scl_inter": _float_or_none(hdr["scl_inter"]),
        "vox_offset": float(hdr["vox_offset"]),
        "intent_code": int(hdr["intent_code"]),
        "dim_info": int(hdr["dim_info"]),
        "xyzt_units": int(hdr["xyzt_units"]),
    }
    slope, inter = props["scl_slope"], props["scl_inter"]
    props["scaled"] = slope is not None and slope != 0 and (slope != 1 or (inter or 0) != 0)
    return props


def _loaded_properties(path: Path) -> dict[str, Any]:
    """What nibabel makes of the file."""
    import nibabel as nib
    import numpy as np

    img = nib.load(path)
    props: dict[str, Any] = {"readable": True, "nibabel_class": type(img).__name__}
    props["shape"] = [int(n) for n in img.shape]
    get_dtype = getattr(img, "get_data_dtype", None)
    dtype = get_dtype() if get_dtype is not None else img.dataobj.dtype
    props["datatype"] = str(np.dtype(dtype).newbyteorder("=").name)
    hdr = img.header
    if hasattr(hdr, "get_zooms"):
        props["zooms"] = [float(z) for z in hdr.get_zooms()]
    if hasattr(hdr, "extensions"):
        props["extensions"] = [int(e.get_code()) for e in hdr.extensions]
    affine = getattr(img, "affine", None)
    if affine is not None:
        props["axcodes"] = "".join(str(c) for c in nib.aff2axcodes(affine))
        props["oblique"] = bool(np.any(nib.affines.obliquity(affine) > 1e-5))
        props["det_sign"] = int(np.sign(np.linalg.det(affine[:3, :3])))
    return props


def describe_nifti(path: Path) -> dict[str, Any]:
    """Properties of a NIfTI-1/2 or Analyze file."""
    props: dict[str, Any] = {"format": "nifti", "compressed": path.name.endswith(".gz")}
    props["pair"] = path.name.lower().endswith((".hdr", ".hdr.gz"))
    try:
        head = _head(path, 552)
    except Exception as exc:  # e.g. a truncated or mislabelled gzip stream
        return {**props, "readable": False, "error": _error(exc)}
    sizeof = _sizeof_hdr(head)
    if sizeof is None:
        return {**props, "readable": False, "error": "unrecognised sizeof_hdr"}
    props["sizeof_hdr"], props["byte_order"] = sizeof
    try:
        props.update(_stored_fields(head, sizeof[0]))
    except Exception as exc:
        props["header_error"] = _error(exc)
    try:
        props.update(_loaded_properties(path))
    except Exception as exc:  # malformed on purpose, or unsupported by nibabel
        props["readable"] = False
        props["error"] = _error(exc)
    return props


def describe_mgh(path: Path) -> dict[str, Any]:
    props: dict[str, Any] = {"format": "mgh", "compressed": path.name.endswith(".mgz")}
    try:
        props.update(_loaded_properties(path))
    except Exception as exc:
        props["readable"] = False
        props["error"] = _error(exc)
    return props


def describe(entry: FileEntry, path: Path) -> dict[str, Any]:
    name = entry.name.lower()
    if name.endswith(NIFTI_SUFFIXES):
        return describe_nifti(path)
    if name.endswith(PAIR_DATA_SUFFIXES):
        return {"format": "pair-data", "compressed": name.endswith(".gz")}
    if name.endswith(MGH_SUFFIXES):
        return describe_mgh(path)
    if name.endswith(TRANSFORM_SUFFIXES):
        return {"format": "transform"}
    if entry.path.startswith("dcm-qa/"):  # scanners' files, often without an extension
        return {"format": "dicom"}
    if name.endswith(".json"):
        return {"format": "json"}
    if name.endswith((".tsv", ".tsv.gz")):
        return {"format": "tsv"}
    if name.endswith(TEXT_SUFFIXES):
        return {"format": "text"}
    return {"format": "other"}


def build_index(catalog: Catalog, *, tier: str = "full") -> dict[str, Any]:
    """Describe every file of ``catalog`` in ``tier`` (downloading as needed)."""
    index = {}
    for entry in catalog.select(tier=tier):
        index[entry.path] = describe(entry, get(entry))
    return dict(sorted(index.items()))


def write_index(index: dict[str, Any], root: Path = REPO_ROOT) -> Path:
    path = root / "catalog" / "index.json"
    path.write_text(json.dumps(index, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return path
