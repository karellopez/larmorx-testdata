# SPDX-License-Identifier: Apache-2.0
"""One line per BIDS sidecar (JSON only) plus sizes of the images in a saved tree listing.
usage: compact.py <ds-meta-dir>"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sidecar import slice_order  # noqa: E402  (our own script)

root = sys.argv[1]
trees = [f for f in os.listdir(root) if f.startswith("tree_")]
sizes = {}
for t in trees:
    for p, size, *_ in json.load(open(os.path.join(root, t))):
        sizes[p] = size
for dp, dn, fn in sorted(os.walk(root)):
    for f in sorted(fn):
        if not f.endswith(".json") or f.startswith(("tree_", "info")) or f == "dataset_description.json":
            continue
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, root)
        try:
            d = json.load(open(p))
        except Exception as e:
            print(rel, "unreadable", e); continue
        if not isinstance(d, dict):
            continue
        g = d.get
        img = rel[:-5] + ".nii.gz"
        sz = sizes.get(img) or sizes.get(rel[:-5] + ".nii")
        parts = [f"{g('MagneticFieldStrength')}T", g('Manufacturer'), g('ManufacturersModelName'),
                 f"TR={g('RepetitionTime')}", f"TE={g('EchoTime')}"]
        for k, lab in (("MultibandAccelerationFactor", "MB"), ("ParallelReductionFactorInPlane", "R"), ("PhaseEncodingDirection", "PE"),
                       ("TotalReadoutTime", "TRT"), ("InversionTime", "TI"), ("EchoTime1", "TE1"), ("EchoTime2", "TE2"), ("Units", "units"),
                       ("B0FieldIdentifier", "B0id"), ("B0FieldSource", "B0src"), ("SeriesDescription", "desc"), ("PulseSequenceDetails", "seq")):
            if k in d:
                parts.append(f"{lab}={d[k]}")
        if "IntendedFor" in d:
            v = d["IntendedFor"]; v = v if isinstance(v, list) else [v]
            parts.append(f"IntendedFor[{len(v)}]={str(v[0])[-50:]}")
        if "SliceTiming" in d:
            parts.append("ST: " + str(slice_order(d["SliceTiming"])))
        print(f"{rel}  [{(sz or 0)/1e6:.1f} MB]  " + " | ".join(str(x) for x in parts))
