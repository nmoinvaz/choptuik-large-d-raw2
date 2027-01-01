#!/usr/bin/env python3
"""Largest differences between two residual dumps, exactly (Fraction of the parts): cmp_F.py A.npz B.npz"""
import sys
from fractions import Fraction

import numpy as np

a, b = (np.load(f)["F"] for f in sys.argv[1:3])
exact = lambda F, i: sum(Fraction(float(F[p, i])) for p in range(F.shape[0]))
d = [(abs(float(exact(a, i) - exact(b, i))), i) for i in range(a.shape[1])]
d.sort(reverse=True)
print(f"{a.shape[1]} components, M = {int(np.load(sys.argv[1])['M'])}")
for v, i in d[:8]:
    print(f"  F[{i}]: |diff| {v:.3e}  A {float(exact(a, i)):.3e}  B {float(exact(b, i)):.3e}")
groups = {}
for v, i in d:
    groups.setdefault(i // int(np.load(sys.argv[1])["M"]), []).append(v)
print("max |diff| per block of M:", " ".join(f"{g}:{max(v):.1e}" for g, v in sorted(groups.items())))
