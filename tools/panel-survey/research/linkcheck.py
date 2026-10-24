# SPDX-License-Identifier: Apache-2.0
"""For a dataset's first subject: do its fmap sidecars carry IntendedFor/B0FieldIdentifier? (JSON only)"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sweep
for ds in sys.argv[1:]:
    tag = sweep.gql('{ dataset(id:"%s") { latestSnapshot { tag description { License Name } } } }' % ds)["dataset"]["latestSnapshot"]
    t = tag["tag"]
    top = sweep.ls(ds, t)
    subs = sorted([f for f in top if f["directory"] and f["filename"].startswith("sub-")], key=lambda f: f["filename"])
    s = subs[0]; base = s["filename"]; lv = sweep.ls(ds, t, s["id"])
    ses = sorted([f for f in lv if f["directory"] and f["filename"].startswith("ses-")], key=lambda f: f["filename"])
    if ses:
        base += "/" + ses[0]["filename"]; lv = sweep.ls(ds, t, ses[0]["id"])
    dirs = {f["filename"]: f for f in lv if f["directory"]}
    out = []
    if "fmap" in dirs:
        for f in sweep.ls(ds, t, dirs["fmap"]["id"]):
            if f["filename"].endswith(".json"):
                d = sweep.getjson(ds, t, f"{base}/fmap/{f['filename']}")
                out.append((f["filename"], "IntendedFor" in d, d.get("B0FieldIdentifier")))
    func = sweep.ls(ds, t, dirs["func"]["id"]) if "func" in dirs else []
    b = [f for f in func if f["filename"].endswith("_bold.json")]
    src = sweep.getjson(ds, t, f"{base}/func/{b[0]['filename']}").get("B0FieldSource") if b else None
    print(ds, t, tag["description"]["License"], tag["description"]["Name"][:50], "| sub", base, "| B0FieldSource", src)
    for o in out[:8]:
        print("    ", o)
