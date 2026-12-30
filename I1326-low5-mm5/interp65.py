#!/usr/bin/env python3
"""interp65.py: Delta at D 6.5 by the polynomial in 1/D through stored rows of points_log_s5.csv (path as argument)."""
import csv, sys
P = {float(r["D"]): float(r["Delta"]) for r in csv.DictReader(open(sys.argv[1]))}
for keys in ([7.0, 6.8, 6.6, 6.4, 6.25], [7.5, 7.0, 6.8, 6.6, 6.4, 6.25], [6.8, 6.6, 6.4, 6.25]):
    xs, s = [1 / k for k in keys], 0
    for i, k in enumerate(keys):
        t = P[k]
        for j, x in enumerate(xs):
            if j != i: t *= (1 / 6.5 - x) / (xs[i] - x)
        s += t
    print(keys, f"{s:.9f}")
