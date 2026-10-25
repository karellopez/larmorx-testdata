# SPDX-License-Identifier: Apache-2.0
"""Metadata sweep of public OpenNeuro MRI datasets: first subject's acquisition facts.

Reads only directory listings and JSON sidecars (no image data). Resumable: results are
appended to meta/sweep.jsonl, one line per dataset.
usage: sweep.py [workers]
"""

import json
import os
import sys
import threading
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "meta", "sweep.jsonl")
GQL = "https://openneuro.org/crn/graphql"
LOCK = threading.Lock()
FIELDS = ("MagneticFieldStrength", "Manufacturer", "ManufacturersModelName", "MultibandAccelerationFactor",
          "RepetitionTime", "EchoTime", "PhaseEncodingDirection", "TotalReadoutTime", "PulseSequenceDetails",
          "SeriesDescription", "ParallelReductionFactorInPlane")


def gql(query, tries=3):
    for k in range(tries):
        try:
            req = urllib.request.Request(GQL, data=json.dumps({"query": query}).encode(),
                                         headers={"content-type": "application/json"})
            with urllib.request.urlopen(req, timeout=90) as r:
                d = json.load(r)
            return d.get("data") or {}
        except Exception:
            time.sleep(2 + 3 * k)
    return {}


def ls(ds, tag, tree=None):
    if tree:
        q = '{ snapshot(datasetId:"%s", tag:"%s") { files(tree:"%s") { id filename size directory } } }' % (ds, tag, tree)
    else:
        q = '{ snapshot(datasetId:"%s", tag:"%s") { files { id filename size directory } } }' % (ds, tag)
    d = gql(q)
    return ((d.get("snapshot") or {}).get("files")) or []


def getjson(ds, tag, path):
    url = f"https://openneuro.org/crn/datasets/{ds}/snapshots/{tag}/files/" + urllib.parse.quote(path.replace("/", ":"))
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            data = r.read(2_000_001)
        if len(data) > 2_000_000:
            return {}
        d = json.loads(data)
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def pick(d):
    return {k: d[k] for k in FIELDS if k in d and not isinstance(d[k], (list, dict))}


def one(ds, tag, lic):
    rec = {"id": ds, "tag": tag, "license": (lic or "")[:60]}
    top = ls(ds, tag)
    if not top:
        rec["error"] = "no listing"
        return rec
    subs = [f for f in top if f["directory"] and f["filename"].startswith("sub-")]
    subs = sorted(subs, key=lambda f: f["filename"])
    rec["n_sub"] = len(subs)
    tj = [f["filename"] for f in top if f["filename"].endswith(("_bold.json", "_T1w.json")) and not f["directory"]]
    top_bold = {}
    for name in [n for n in tj if n.endswith("_bold.json")][:1]:
        top_bold = getjson(ds, tag, name)
    if not subs:
        return rec
    s = subs[0]
    rec["sub"] = s["filename"]
    lv = ls(ds, tag, s["id"])
    ses = [f for f in lv if f["directory"] and f["filename"].startswith("ses-")]
    base = s["filename"]
    if ses:
        ses = sorted(ses, key=lambda f: f["filename"])
        rec["n_ses"] = len(ses)
        base = base + "/" + ses[0]["filename"]
        lv = ls(ds, tag, ses[0]["id"])
    dirs = {f["filename"]: f for f in lv if f["directory"]}
    rec["datatypes"] = sorted(dirs)
    func = ls(ds, tag, dirs["func"]["id"]) if "func" in dirs else []
    bolds = [f for f in func if f["filename"].endswith(("_bold.nii.gz", "_bold.nii"))]
    rec["n_bold"] = len(bolds)
    rec["bold_mb"] = round(sum(int(f["size"] or 0) for f in bolds) / 1e6, 1)
    rec["max_bold_mb"] = round(max([int(f["size"] or 0) for f in bolds] or [0]) / 1e6, 1)
    rec["echo"] = any("_echo-" in f["filename"] for f in bolds)
    rec["sbref"] = any(f["filename"].endswith(("_sbref.nii.gz", "_sbref.nii")) for f in func)
    if "fmap" in dirs:
        fm = ls(ds, tag, dirs["fmap"]["id"])
        suf = set()
        for f in fm:
            n = f["filename"]
            if n.endswith((".nii.gz", ".nii")):
                suf.add(n.split("_")[-1].split(".")[0])
        rec["fmap"] = sorted(suf)
    if "anat" in dirs:
        an = ls(ds, tag, dirs["anat"]["id"])
        rec["anat"] = sorted({f["filename"].split("_")[-1].split(".")[0] for f in an if f["filename"].endswith((".nii.gz", ".nii"))})
        rec["anat_mb"] = round(sum(int(f["size"] or 0) for f in an if f["filename"].endswith((".nii.gz", ".nii"))) / 1e6, 1)
    bj = [f["filename"] for f in func if f["filename"].endswith("_bold.json")]
    d = {}
    if bj:
        d = getjson(ds, tag, f"{base}/func/{bj[0]}")
    merged = dict(top_bold)
    merged.update(d)
    if "SliceTiming" in merged and isinstance(merged["SliceTiming"], list):
        st = merged["SliceTiming"]
        rec["n_slices"] = len(st)
        rec["st_distinct"] = len(set(round(float(t), 4) for t in st if isinstance(t, (int, float))))
    rec["bold"] = pick(merged)
    if "MagneticFieldStrength" not in merged and "anat" in dirs:
        an = ls(ds, tag, dirs["anat"]["id"])
        aj = [f["filename"] for f in an if f["filename"].endswith("_T1w.json")]
        if aj:
            rec["t1w"] = pick(getjson(ds, tag, f"{base}/anat/{aj[0]}"))
    return rec


def main(workers=3):
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT):
            try:
                done.add(json.loads(line)["id"])
            except Exception:
                pass
    items, after = [], None
    while True:
        a = f', after:"{after}"' if after else ""
        d = gql('{ datasets(modality: "MRI", first: 100, filterBy: {public: true}%s) { pageInfo { hasNextPage endCursor } edges { node { id latestSnapshot { tag description { License } } } } } }' % a)
        r = d.get("datasets") or {}
        for e in r.get("edges") or []:
            n = (e or {}).get("node") or {}
            s = n.get("latestSnapshot") or {}
            if n.get("id") and s.get("tag"):
                items.append((n["id"], s["tag"], (s.get("description") or {}).get("License")))
        if not (r.get("pageInfo") or {}).get("hasNextPage"):
            break
        after = r["pageInfo"]["endCursor"]
    print(len(items), "datasets;", len(done), "done", flush=True)
    todo = [x for x in items if x[0] not in done]

    def work(x):
        try:
            rec = one(*x)
        except Exception as e:  # untrusted metadata: never stop the sweep
            rec = {"id": x[0], "tag": x[1], "error": repr(e)[:200]}
        with LOCK:
            with open(OUT, "a") as f:
                f.write(json.dumps(rec) + "\n")
        return rec["id"]

    with ThreadPoolExecutor(workers) as ex:
        for k, _ in enumerate(ex.map(work, todo)):
            if k % 50 == 0:
                print(k, "of", len(todo), flush=True)
    print("SWEEP FINISHED", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
