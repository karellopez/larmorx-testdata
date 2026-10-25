# SPDX-License-Identifier: Apache-2.0
"""ds004958 (the FreeSurfer Maintenance Dataset): every subject's rest BOLD, its size, and what
its header promises (from the first 64 KiB, by an HTTP range request): to find a subject whose
BOLD is complete, after sub-fsm02cd's turned out truncated (its gzip stream ends after 101.7 of
its 563 volumes; the file's size is exactly 109 MiB).

usage: fsm_bold.py   (prints one line per subject)
"""

import json
import struct
import urllib.request
import zlib

DS, TAG = "ds004958", "1.0.0"
GQL = "https://openneuro.org/crn/graphql"


def listing(tree=""):
    args = f'(tree:"{tree}")' if tree else ""
    q = '{ snapshot(datasetId:"%s", tag:"%s") { files%s { id filename size directory annexed urls } } }'
    req = urllib.request.Request(
        GQL, data=json.dumps({"query": q % (DS, TAG, args)}).encode(),
        headers={"content-type": "application/json"},
    )  # fmt: skip
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)["data"]["snapshot"]["files"]


def header(url):
    req = urllib.request.Request(url, headers={"Range": "bytes=0-65535"})
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read()
    h = zlib.decompressobj(16 + zlib.MAX_WBITS).decompress(raw)[:348]
    dim = struct.unpack("<8h", h[40:56])
    return dim[1 : 1 + dim[0]], struct.unpack("<h", h[70:72])[0], struct.unpack("<h", h[72:74])[0]


for s in listing():
    if not (s["directory"] and s["filename"].startswith("sub-")):
        continue
    func = [f for f in listing(s["id"]) if f["filename"] == "func"]
    if not func:
        print(s["filename"], "no func")
        continue
    for f in listing(func[0]["id"]):
        if f["filename"].endswith("_bold.nii.gz"):
            dim, dt, bp = header(f["urls"][0])
            n = 1
            for x in dim:
                n *= x
            raw = n * bp // 8
            print(f"{s['filename']} {f['filename']} {int(f['size']):,} bytes; header {dim} "
                  f"datatype {dt}, {raw:,} bytes raw; ratio {raw / int(f['size']):.2f}; "
                  f"exact MiB: {int(f['size']) % (1 << 20) == 0}")  # fmt: skip
