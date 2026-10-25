# SPDX-License-Identifier: Apache-2.0
"""Summaries of meta/sweep.jsonl for the panel criteria. usage: analyze.py <sweep.jsonl>"""

import collections
import json
import sys

recs = {}
for line in open(sys.argv[1]):
    try:
        r = json.loads(line)
        recs[r["id"]] = r
    except Exception:
        pass
recs = list(recs.values())


def g(r, k):
    b = r.get("bold") or {}
    t = r.get("t1w") or {}
    return b.get(k, t.get(k))


def fs(r):
    v = g(r, "MagneticFieldStrength")
    try:
        return float(str(v).rstrip("Tt"))
    except Exception:
        return None


def man(r):
    m = str(g(r, "Manufacturer") or "?").lower()
    for k in ("siemens", "ge", "philips", "canon", "toshiba", "bruker", "united", "hitachi"):
        if m.startswith(k) or (k == "ge" and "general" in m):
            return k
    return m


def lic(r):
    return (r.get("license") or "").strip()[:14]


def row(r):
    b = r.get("bold") or {}
    return (f"{r['id']} {lic(r):14s} {fs(r)}T {man(r):8s} {str(g(r, 'ManufacturersModelName'))[:18]:18s} "
            f"MB={b.get('MultibandAccelerationFactor')} TR={b.get('RepetitionTime')} nsub={r.get('n_sub')} "
            f"nbold={r.get('n_bold')} boldMB={r.get('bold_mb')} max={r.get('max_bold_mb')} echo={r.get('echo')} "
            f"sbref={r.get('sbref')} fmap={r.get('fmap')} anat={r.get('anat')} sl={r.get('n_slices')}/{r.get('st_distinct')}")


print(len(recs), "records;", sum(1 for r in recs if r.get("error")), "errors")
print("field strength:", collections.Counter(fs(r) for r in recs).most_common(12))
print("manufacturer:", collections.Counter(man(r) for r in recs).most_common(10))
print("\n## 1.5 T")
for r in recs:
    if fs(r) and 1.0 <= fs(r) < 2.0:
        print(row(r))
print("\n## MB >= 6 (or slices/distinct >= 6)")
for r in recs:
    mb = (r.get("bold") or {}).get("MultibandAccelerationFactor")
    ratio = (r.get("n_slices") or 0) / (r.get("st_distinct") or 1) if r.get("st_distinct") else 0
    if (isinstance(mb, (int, float)) and mb >= 6) or ratio >= 6:
        print(row(r))
print("\n## non-Siemens with multiband (MB > 1 or repeated slice times)")
for r in recs:
    mb = (r.get("bold") or {}).get("MultibandAccelerationFactor")
    ratio = (r.get("n_slices") or 0) / (r.get("st_distinct") or 1) if r.get("st_distinct") else 0
    if man(r) in ("ge", "philips") and ((isinstance(mb, (int, float)) and mb > 1) or ratio >= 2):
        print(row(r))
print("\n## MP2RAGE-like anat (3 T)")
for r in recs:
    an = " ".join(r.get("anat") or [])
    if any(k in an for k in ("UNIT1", "MP2RAGE", "T1map")) and (fs(r) or 0) < 5:
        print(row(r))
print("\n## multi-echo BOLD")
for r in recs:
    if r.get("echo"):
        print(row(r))
print("\n## GE or Philips phasediff / phase1")
for r in recs:
    fm = r.get("fmap") or []
    if man(r) in ("ge", "philips") and any(k in fm for k in ("phasediff", "phase1", "fieldmap")):
        print(row(r))
