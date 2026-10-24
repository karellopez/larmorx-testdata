# SPDX-License-Identifier: Apache-2.0
"""The panel's facts as the files state them: every image's header (shape, data type, voxel
size, scaling, orientation, transform codes, header extensions) and every sidecar's
acquisition fields (the ones the proposal and the sources pages cite), from the fetched files.

Writes ``<out>/headers.json`` and prints one line per image and per sidecar, for checking the
proposal's claims (``docs/panel.md``, "Checked after the fetch").

usage: check_headers.py <out dir>   (reads the catalog of this checkout and the download cache)
"""

from __future__ import annotations

import json
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import larmorx_testdata as td

FIELDS = (
    "Manufacturer", "ManufacturersModelName", "MagneticFieldStrength", "RepetitionTime",
    "EchoTime", "EchoTime1", "EchoTime2", "InversionTime", "MultibandAccelerationFactor",
    "ParallelReductionFactorInPlane", "PhaseEncodingDirection", "TotalReadoutTime",
    "EffectiveEchoSpacing", "IntendedFor", "B0FieldIdentifier", "B0FieldSource", "Units",
    "DelayTime", "SliceThickness", "SpacingBetweenSlices", "PulseSequenceDetails",
    "SeriesDescription", "dcmmeta_shape", "SpatialReference",
)  # fmt: skip


def slice_order(st: list[float]) -> str:
    n, uniq = len(st), sorted(set(st))
    order = sorted(range(n), key=lambda i: (st[i], i))
    if len(uniq) < n:
        return f"{n} slices, {len(uniq)} distinct times (multiband {n // len(uniq)})"
    if order == list(range(n)):
        kind = "ascending"
    elif order == list(range(n))[::-1]:
        kind = "descending"
    elif order[: (n + 1) // 2] == list(range(0, n, 2)):
        kind = "interleaved, slice 0 first"
    elif order[: n // 2] == list(range(1, n, 2)):
        kind = "interleaved, slice 1 first"
    else:
        kind = "other"
    return f"{n} slices, {kind}, last at {max(st):.4g} s"


def integrity(path: Path) -> dict:
    """The whole file read: is its gzip stream complete, and does it hold as many bytes as its
    header says (vox_offset + every voxel)?"""
    import zlib

    with path.open("rb") as f:
        raw_head = f.read(2)
    gz = raw_head == b"\x1f\x8b"
    d = zlib.decompressobj(16 + zlib.MAX_WBITS) if gz else None
    n, head = 0, b""
    with path.open("rb") as f:
        while chunk := f.read(1 << 22):
            out = d.decompress(chunk) if gz else chunk
            if len(head) < 352:
                head += out[: 352 - len(head)]
            n += len(out)
    (sz,) = struct.unpack("<i", head[:4])
    e = "<" if sz == 348 else ">"
    dim = struct.unpack(e + "8h", head[40:56])
    bitpix = struct.unpack(e + "h", head[72:74])[0]
    (vox,) = struct.unpack(e + "f", head[108:112])
    voxels = 1
    for x in dim[1 : 1 + dim[0]]:
        voxels *= x
    want = int(vox) + voxels * bitpix // 8
    return {
        "gzip_complete": (d.eof if gz else None),
        "bytes": n,
        "header_bytes": want,
        "complete": n >= want and (d.eof if gz else True),
    }


def extensions(path: Path) -> list[str]:
    import gzip

    opener = gzip.open if path.read_bytes()[:2] == b"\x1f\x8b" else open
    with opener(path, "rb") as f:
        head = f.read(352 + (1 << 20))
    if len(head) < 352 or head[348] == 0:
        return []
    out, off = [], 352
    (vox,) = struct.unpack("<f", head[108:112])
    while off + 8 <= min(int(vox), len(head)):
        esize, ecode = struct.unpack("<ii", head[off : off + 8])
        if esize <= 8:
            break
        body = head[off + 8 : off + esize].rstrip(b"\0")
        out.append(f"ecode {ecode}, {esize} bytes: {body[:160].decode('latin-1')!r}")
        off += esize
    return out


def main() -> None:
    import nibabel as nib
    import numpy as np

    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    rows = {}
    for e in td.select(tier="full", tags={"panel"}):
        p = td.get(e)
        if e.path.endswith((".nii", ".nii.gz")):
            img = nib.load(str(p))
            h = img.header
            slope, inter = img.dataobj.slope, img.dataobj.inter
            r = {
                "shape": list(img.shape),
                "dtype": str(h.get_data_dtype()),
                "zooms": [round(float(z), 4) for z in h.get_zooms()],
                "scl": [None if slope is None or np.isnan(slope) else float(slope),
                        None if inter is None or np.isnan(inter) else float(inter)],
                "axcodes": "".join(nib.aff2axcodes(img.affine)),
                "codes": [int(h["qform_code"]), int(h["sform_code"])],
                "extensions": extensions(p),
                "integrity": integrity(p),
            }  # fmt: skip
            ok = (
                "complete"
                if r["integrity"]["complete"]
                else (
                    f"TRUNCATED: {r['integrity']['bytes']:,} of {r['integrity']['header_bytes']:,} bytes"
                )
            )
            print(f"IMG  {e.path}: {r['shape']} {r['dtype']} {r['zooms']} scl {r['scl']} "
                  f"{r['axcodes']} q/s {r['codes']} ext {len(r['extensions'])} {ok}")  # fmt: skip
            for x in r["extensions"]:
                print(f"       {x[:200]}")
        elif e.path.endswith(".json"):
            d = json.loads(p.read_text(encoding="utf-8"))
            if not isinstance(d, dict):
                continue
            r = {k: d[k] for k in FIELDS if k in d}
            if "SliceTiming" in d:
                r["SliceTiming"] = slice_order(d["SliceTiming"])
            if "dcmmeta_shape" in r:
                r["dcmmeta_shape"] = list(r["dcmmeta_shape"])
            print(f"JSON {e.path}: {json.dumps(r)[:600]}")
        else:
            continue
        rows[e.path] = r
    (out / "headers.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
