# cmp.py ROWS TABLE: the redone horizon cases against the formula and the stored table, and the two harmonic counts against each other
import csv, json, math, sys
rows = [json.loads(l[4:]) for l in open(sys.argv[1]) if l.startswith("ROW ")]
if rows: print("keys", " ".join(rows[0]))
old = {}
for r in csv.DictReader(open(sys.argv[2])): old.setdefault((r["solution"], f'{float(r["D"]):.4f}'), []).append(float(r["two_p2"]))
seen = {}
for r in sorted(rows, key=lambda r: (int(r["solution"]), float(r["D"]))):
    x, d = float(r["two_p2"]), float(r["Delta"]); w = math.sqrt(x); f = 0.437 * math.exp(-2 * math.pi ** 2 / d); k = (r["solution"], f'{float(r["D"]):.4f}')
    rest = {q: r[q] for q in ("p1", "p_tail", "constraint", "steps", "s", "seconds") if q in r}
    print("solution", *k, "M", r["M"], f"two_p2 {x:.12e} wave {w:.5e}{f" formula {f:.3e} ({w / f - 1:+.1%})" if d > 2.5 else ""} stored", [f"{v:.3e}" for v in old.get(k, [])], rest)
    if k in seen: print("   two harmonic counts differ by", f"{x / seen[k] - 1:+.1e}")
    seen[k] = x
