# SPDX-License-Identifier: Apache-2.0
import json, sys, statistics
d = json.load(open(sys.argv[1]))
key = sys.argv[2] if len(sys.argv) > 2 else 'advancedSearch'
r = (d.get('data') or {}).get(key)
if not r:
    print('no data', str(d.get('errors'))[:300]); sys.exit()
print(r['pageInfo'])
for e in r['edges'] or []:
    n = (e or {}).get('node')
    if not n: continue
    s = n.get('latestSnapshot') or {}; m = n.get('metadata') or {}
    summ = s.get('summary') or {}
    ages = [a for a in (m.get('ages') or []) if a is not None]
    ag = f"age {min(ages):.0f}-{statistics.median(ages):.0f}-{max(ages):.0f}" if ages else 'age ?'
    print(n['id'], s.get('tag'), f"{(s.get('size') or 0)/1e9:.1f}GB", (s.get('description') or {}).get('License'),
          f"n={len(summ.get('subjects') or [])}", summ.get('modalities'), '|', (n.get('name') or '')[:70], '|', (m.get('dxStatus') or '')[:40], ag)
