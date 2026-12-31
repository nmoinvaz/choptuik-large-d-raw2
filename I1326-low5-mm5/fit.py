#!/usr/bin/env python3
"""fit.py D...: Delta at each D by the polynomial in 1/D through the solved points, at orders 4 to 8 (a spread, not a bound)"""
import sys
from mpmath import mp, mpf

mp.dps = 40
PTS = [("7.5", "7.50878683409495801"), ("7", "8.27828618448669"), ("6.7947", "8.647489142"), ("6.6", "9.031752039"),
       ("6.5", "9.243318020"), ("6.4205", "9.418868089"), ("6.25", "9.818630875")]
for D in sys.argv[1:]:
    x, out = 1 / mpf(D), []
    for n in range(4, len(PTS) + 1):
        near = sorted(PTS, key=lambda p: abs(1 / mpf(p[0]) - x))[:n]
        v = sum(mpf(y) * mp.fprod((x - 1 / mpf(b)) / (1 / mpf(a) - 1 / mpf(b)) for b, _ in near if b != a) for a, y in near)
        out.append(f"{n} points {mp.nstr(v, 12)}")
    print(D, "  ".join(out))
