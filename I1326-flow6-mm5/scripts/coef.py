#!/usr/bin/env python3
"""coef.py FILES...: size of the cone series coefficients (largest over the pieces) at a few orders, and the grid sizes"""
import sys
def load(p):
    t = open(p).read().split("\n")
    S, K = int(t[2].split()[2]), int(t[3].split()[8])
    i, u = 4, []
    for j in range(S):
        J, mm = map(int, t[i].split()); i += 1
        u.append((J, [float(v.split()[0]) for v in t[i:i + mm]])); i += mm
    return K, u
for f in sys.argv[1:]:
    K, u = load(f)
    print(f"{f.split('/')[-1]:24s} J {min(J for J, _ in u)}-{max(J for J, _ in u)}", " ".join(f"k{k} {max(abs(v[-(K + 1) + k]) for _, v in u):.1e}" for k in (5, 10, 15, 20, 30, 40, 50)))
