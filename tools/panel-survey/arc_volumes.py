# SPDX-License-Identifier: Apache-2.0
"""Lesion volumes of the ds004884 candidate sessions (downloads only the masks, ~20 KB each).

usage: arc_volumes.py <out-dir>   (reads <out-dir>/arc_grids.json, writes <out-dir>/arc_volumes.json)
"""

import gzip
import json
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np


def volume(c):
    url = c["mask"]["urls"][0]
    with urllib.request.urlopen(url, timeout=120) as r:
        raw = r.read(2_000_000)
    import nibabel as nib

    img = nib.Nifti1Image.from_bytes(gzip.decompress(raw))
    d = np.asanyarray(img.dataobj)
    vox = float(np.prod(img.header.get_zooms()[:3]))
    return {
        "mask": c["mask"]["path"],
        "values": sorted(float(v) for v in np.unique(d))[:6],
        "voxels": int(np.count_nonzero(d)),
        "ml": round(np.count_nonzero(d) * vox / 1000.0, 2),
        "t1w": [(t["path"], t["size"]) for t in c["t1w"]],
        "bold": [(b["path"], b["size"]) for b in c["bold"]],
        "ref": [(f["path"], f["size"]) for f in c["ref"]],
        "axcodes": "".join(nib.aff2axcodes(img.affine)),
        "centroid_mm": [
            round(float(v), 1) for v in (img.affine @ np.r_[np.argwhere(d).mean(0), 1])[:3]
        ]
        if d.any()
        else None,
    }


def main():
    out = sys.argv[1]
    with open(os.path.join(out, "arc_grids.json")) as f:
        cands = json.load(f)
    with ThreadPoolExecutor(6) as pool:
        vols = list(pool.map(volume, cands))
    with open(os.path.join(out, "arc_volumes.json"), "w") as f:
        json.dump(vols, f, indent=1)


if __name__ == "__main__":
    main()
