#!/usr/bin/env python3
"""plan.py SOLUTION D HARM [u0]: the walk's M, N and layout at D (log_chain.grids with --cone=64) and the note's memory formula, for the period of fc.py"""
import sys
import numpy as np
import fc
k, D, harm = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]); P = float(fc.forecast(k, D, 5)[0]); cone = 64.0
u0 = float(sys.argv[4]) if len(sys.argv) > 4 else None
if u0 is None: u0 = 0.054 / np.exp(0)  # replaced by caller
cut, ue = 0.4, 1.3
q = max(2, int(np.ceil(P * np.log1p(cut / u0) / 2.9))); c = round(cone * max(1, P * np.log((ue + u0) / (cut + u0)) / 4.8)); N = 36 * q + c; M = 4 * round(harm * P / 4) + 1
def gb(M, a, c): return 3.2e-8 * (M + 1) ** 2 * (29.5 * a + c * (c + 1))
for MM, NN in ((M, N), (M + 8, N), (M + 8, N + 4 * q + 4)):
    cc = c if NN == N else c + 4 * q + 4 - 0; a = NN - cc
    print(f"period {P:.6f} u0 {u0}: M {MM} N {NN} ({q} pieces, a {a}, c {cc}): factors {gb(MM, a, cc):.1f} GB, peak {1.6 * gb(MM, a, cc):.1f} to {2.8 * gb(MM, a, cc):.1f} GB")
