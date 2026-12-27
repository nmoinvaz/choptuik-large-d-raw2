"""changes_at.py DIR: each change of label in a bisection's folder, by distance from p*, with the two runs beside it."""
import json
import sys

sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt

d = sys.argv[1]
A = json.load(open(d + "/analysis.json"))
b = json.load(open(d + "/bisect.json"))
runs = {v[0]: v[1] for v in b["runs"] + nt.scanned(d)}
pstar = A["pstar"]
print(f"p* {pstar!r}, final bracket {b['hi'] - b['lo']:.2e}, {len(runs)} runs")
for dist, p, q in sorted(nt.changes(list(runs.items()), pstar), key=lambda w: w[1]):
    for v in (p, q):
        m = nt.meta_of(f"{d}/run_{v!r}.npz")
        print(f"  p - p* {v - pstar:+.3e}  {m['outcome']:17s} {m.get('why') or '':10s} t {m['t_end']:.6f} "
              f"s {m.get('smin_deep', m['smin']):.3e} deep 2m/r {m['deep_mu']:.5f} at {m['deep_mu_at']:.3f} "
              f"zeros {m['zeros']}")
    print()
