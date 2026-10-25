# SPDX-License-Identifier: Apache-2.0
"""Which ds004884 (Aphasia Recovery Cohort) sessions have a manual lesion mask, a T1w and BOLD.

Metadata only: OpenNeuro's GraphQL listings, plus the first bytes of the NIfTI files (HTTP range
requests of at most 64 KiB, decompressed for the 348-byte header). Results:
``<out>/arc_lesions.json`` (every mask with its session's files) and
``<out>/arc_grids.json`` (the headers of the candidate sessions' T1w, mask and reference image).

usage: arc_lesions.py <out-dir> [--headers]
"""

import json
import os
import struct
import sys
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

DS, TAG = "ds004884", "1.0.2"
GQL = "https://openneuro.org/crn/graphql"


def gql(query):
    req = urllib.request.Request(
        GQL,
        data=json.dumps({"query": query}).encode(),
        headers={"content-type": "application/json"},
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                d = json.load(r)
            break
        except OSError:
            if attempt == 3:
                raise
    if d.get("errors") and not d.get("data"):
        raise SystemExit(str(d["errors"])[:500])
    return d["data"]


def listing(tree=None):
    args = f'(tree:"{tree}")' if tree else ""
    q = '{ snapshot(datasetId:"%s", tag:"%s") { files%s { id filename size directory annexed urls } } }'
    return gql(q % (DS, TAG, args))["snapshot"]["files"]


def walk(files, prefix, out, depth):
    for f in files:
        p = f"{prefix}/{f['filename']}" if prefix else f["filename"]
        if f["directory"]:
            if depth > 0:
                walk(listing(f["id"]), p, out, depth - 1)
        else:
            out.append({"path": p, "size": int(f["size"] or 0), "urls": f["urls"]})
    return out


def header(url):
    """The NIfTI-1 header fields that define the grid, from the file's first bytes."""
    req = urllib.request.Request(url, headers={"Range": "bytes=0-65535"})
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read()
    if raw[:2] == b"\x1f\x8b":
        raw = zlib.decompressobj(16 + zlib.MAX_WBITS).decompress(raw)
    h = raw[:348]
    (sz,) = struct.unpack("<i", h[:4])
    e = "<" if sz == 348 else ">"
    dim = struct.unpack(e + "8h", h[40:56])
    datatype = struct.unpack(e + "h", h[70:72])[0]
    pixdim = struct.unpack(e + "8f", h[76:108])
    qform, sform = struct.unpack(e + "2h", h[252:256])
    quat = struct.unpack(e + "6f", h[256:280])
    srow = struct.unpack(e + "12f", h[280:328])
    return {
        "dim": dim[1 : 1 + dim[0]],
        "datatype": datatype,
        "pixdim": [round(p, 6) for p in pixdim[1:4]],
        "qform_code": qform,
        "sform_code": sform,
        "quatern": [round(q, 5) for q in quat],
        "srow": [round(v, 4) for v in srow],
    }


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    top = listing()
    deriv = next(f for f in top if f["filename"] == "derivatives")
    lm = next(f for f in listing(deriv["id"]) if f["filename"] == "lesion_masks")
    subs = [f for f in listing(lm["id"]) if f["directory"]]
    raw_subs = {
        f["filename"]: f for f in top if f["directory"] and f["filename"].startswith("sub-")
    }
    print(len(subs), "subjects with lesion masks;", len(raw_subs), "subjects", file=sys.stderr)

    def one(sub):
        masks = walk(listing(sub["id"]), f"derivatives/lesion_masks/{sub['filename']}", [], 3)
        masks = [m for m in masks if m["path"].endswith(".nii.gz")]
        sessions = {}
        for m in masks:
            ses = m["path"].split("/")[3]
            sessions.setdefault(ses, None)
        rs = raw_subs.get(sub["filename"])
        if rs:
            for s in listing(rs["id"]):
                if s["directory"] and s["filename"] in sessions:
                    sessions[s["filename"]] = walk(
                        listing(s["id"]), f"{sub['filename']}/{s['filename']}", [], 2
                    )
        return {"subject": sub["filename"], "masks": masks, "sessions": sessions}

    with ThreadPoolExecutor(6) as pool:
        recs = list(pool.map(one, subs))
    with open(os.path.join(out, "arc_lesions.json"), "w") as f:
        json.dump(recs, f, indent=0)

    if "--headers" not in sys.argv:
        return
    cands = []
    for r in recs:
        for m in r["masks"]:
            ses = m["path"].split("/")[3]
            files = r["sessions"].get(ses) or []
            t1 = [f for f in files if f["path"].endswith("_T1w.nii.gz")]
            bold = [f for f in files if f["path"].endswith("_bold.nii.gz")]
            ref = m["path"].split("/")[-1].replace("_desc-lesion_mask.nii.gz", ".nii.gz")
            reff = [f for f in files if f["path"].endswith(ref)]
            if t1 and bold:
                cands.append({"mask": m, "t1w": t1, "bold": bold, "ref": reff})
    print(len(cands), "candidate sessions (mask + T1w + BOLD)", file=sys.stderr)

    def hdrs(c):
        def h(f):
            try:
                return header(f["urls"][0])
            except Exception as exc:
                return {"error": str(exc)[:200]}

        c["mask_header"] = h(c["mask"])
        for f in c["t1w"] + c["ref"]:
            f["header"] = h(f)
        return c

    with ThreadPoolExecutor(6) as pool:
        cands = list(pool.map(hdrs, cands))
    with open(os.path.join(out, "arc_grids.json"), "w") as f:
        json.dump(cands, f, indent=1)


if __name__ == "__main__":
    main()
