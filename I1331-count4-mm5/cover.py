"""Do the ellipses of rt_rings.csv for one solution, D and M cover re lo..hi, im -0.02..0.52?

usage: cover.py RINGS SOLUTION M lo hi [--D=4] [--mutate=drop|thin]
An ellipse about a real rate is convex and symmetric about the real axis, so it holds a rectangle when it holds its two
upper corners. The rectangles of all ellipses must tile lo..hi. drop leaves out the second ellipse, thin halves every b.
"""
import csv
import math
import sys

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
kw = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
path, sol, M, lo, hi = pos[0], pos[1], pos[2], float(pos[3]), float(pos[4])
D = float(kw.get("D", 4))
rows = [r for r in csv.DictReader(open(path)) if (r["solution"], r["M"]) == (sol, M) and float(r["D"]) == D]
rows.sort(key=lambda r: float(r["re"]))
if kw.get("mutate") == "drop":
    del rows[1]
spans = []
for r in rows:
    c, a, b = float(r["re"]), float(r["a"]), float(r["b"])
    if kw.get("mutate") == "thin":
        b /= 2
    if b > 0.52:
        h = a * math.sqrt(1 - (0.52 / b) ** 2)
        spans.append((c - h, c + h))
        print(f"ellipse about {c}, {a} by {b}: holds re {c - h:.4f}..{c + h:.4f}")
at = lo
for l, r in sorted(spans):
    if l <= at:
        at = max(at, r)
ok = at >= hi
print(f"solution {sol} D {D:g} M {M}: re {lo}..{at:.4f} covered of {lo}..{hi}: {'ok' if ok else 'FAILED'}")
sys.exit(0 if ok else 1)
