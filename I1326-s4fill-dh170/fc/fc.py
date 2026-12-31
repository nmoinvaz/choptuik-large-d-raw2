#!/usr/bin/env python3
"""fc.py: forecast of the period of solution 4 (and 5 and 3) at the new D, by the polynomial in ln(D - 2) through the six nearest stored values.

    fc.py IN_DIR OUT_TXT

Stored values: the shooting solver's SOLVED lines under IN_DIR/raw2/I1326-low4-mm5/s4walk/M96 for D 5 to 6, hp/data/points_log_s4.csv elsewhere
(its D 5.62, 5.75 have no state of the shooting form here).  Exact interpolation (mpmath, 40 digits), degree 5.  Also leave-one-out: each stored
D from the other values, as the measure of the forecast's own error.
"""
import csv
import glob
import os
import re
import sys

import mpmath as mp

mp.mp.dps = 40
IN, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("REPO", "/home/nathan/Worktrees/choptuik-large-d/s4fill")
LAST = re.compile(r"^SOLVED.*? D ([0-9.]+) Delta ([0-9.]+) M (\d+)", re.M)


def stored():
    pts = {}
    for r in csv.DictReader(open(f"{ROOT}/hp/data/points_log_s4.csv")):
        pts[r["D"]] = ("log", mp.mpf(r["Delta"]))
    for f in glob.glob(f"{IN}/raw2/I1326-low4-mm5/s4walk/M96/*.log"):
        if "pre_" in f or "rough" in f: continue
        m = LAST.search(open(f).read())
        if m and 5 <= float(m[1]) <= 6.0 and int(m[3]) == 96:
            pts[m[1]] = ("rt", mp.mpf(m[2]))
    return sorted((mp.mpf(k), v[0], v[1]) for k, v in pts.items())


def interp(pts, D, n=6):
    near = sorted(pts, key=lambda p: abs(mp.log(p[0] - 2) - mp.log(D - 2)))[:n]
    x = [mp.log(p[0] - 2) for p in near]; y = [p[2] for p in near]
    t = mp.log(D - 2); s = mp.mpf(0)
    for i in range(n):
        w = mp.mpf(1)
        for j in range(n):
            if j != i: w *= (t - x[j]) / (x[i] - x[j])
        s += w * y[i]
    return s, sorted(p[0] for p in near)


pts = [p for p in stored() if p[0] <= 9]
with open(OUT, "w") as f:
    print("stored values used (D, kind, Delta):", file=f)
    for D, k, v in pts: print(f"  {mp.nstr(D, 8):>8} {k:4} {mp.nstr(v, 14)}", file=f)
    print("\nleave-one-out: stored value minus the forecast from the six nearest others", file=f)
    worst = 0
    for i, (D, k, v) in enumerate(pts):
        rest = pts[:i] + pts[i + 1:]
        if not (pts[0][0] < D < pts[-1][0]): continue
        e, _ = interp(rest, D)
        print(f"  {mp.nstr(D, 8):>8} {k:4} {mp.nstr(v - e, 3):>10}", file=f)
        if 5.2 < D < 8: worst = max(worst, abs(v - e))
    print(f"  largest inside 5.2..8: {mp.nstr(worst, 3)}", file=f)
    print("\nforecast (D, Delta, the six nearest D)", file=f)
    for D in "5.6 5.7 5.8 5.9 6.1 6.2 6.35 6.5 6.65 6.8 7.2 7.4 6.3 6.45 6.55 6.75 6.9 7.1 7.35".split():
        e, nb = interp(pts, mp.mpf(D))
        print(f"  {D:>5} {mp.nstr(e, 12)}  {[float(mp.nstr(b, 5)) for b in nb]}", file=f)
print(open(OUT).read())
