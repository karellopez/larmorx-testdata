# SPDX-License-Identifier: Apache-2.0
"""Download the T1w, the T2w and the lesion mask of chosen ds004884 sessions (URLs from
arc_lesions.json) into <dest>/<sub>/<ses>/.

usage: arc_fetch.py <out-dir> <dest> <sub>/<ses> ..."""

import json
import os
import sys
import urllib.request

out, dest, want = sys.argv[1], sys.argv[2], sys.argv[3:]
with open(os.path.join(out, "arc_lesions.json")) as f:
    recs = json.load(f)
for r in recs:
    for ses, files in r["sessions"].items():
        if f"{r['subject']}/{ses}" not in want or not files:
            continue
        d = os.path.join(dest, r["subject"], ses)
        os.makedirs(d, exist_ok=True)
        for f in files:
            if f["path"].endswith(("_T1w.nii.gz", "_T2w.nii.gz")):
                p = os.path.join(d, os.path.basename(f["path"]))
                if not os.path.exists(p):
                    urllib.request.urlretrieve(f["urls"][0], p)
        for m in r["masks"]:
            if m["path"].split("/")[3] == ses:
                p = os.path.join(d, os.path.basename(m["path"]))
                if not os.path.exists(p):
                    urllib.request.urlretrieve(m["urls"][0], p)
        print("fetched", r["subject"], ses)
