"""A guess for F over a rest with no fitted number, F = C/sqrt(C^2-1), C linear in ln T over a boost of w. Argument: reversal_chain.csv."""
import csv
import math
import sys

import numpy as np

d = np.load("rates.npz")
chain = {(int(r["solution"]), float(r["D"])): float(r["center_b_over_d"]) for r in csv.DictReader(open(sys.argv[1]))}
print("D s h b/d | guess at 0.3 0.5 0.7 h | F at 0.3 0.5 0.7 h | rms miss 0.25-0.6 h, 0.4-0.75 h | spread of F 0.25-0.6 h")
for D, ks in ((3.5, (3, 4)), (4.0, (2, 3, 4)), (5.0, (3, 4)), (6.0, (3, 4, 5))):
    for k in ks:
        L, F = d[f"{k}_{D}"]
        h = float(d[f"h_{k}_{D}"])
        x, n = L / h, D - 2
        s = math.sqrt(n + 1)
        w = math.log((s + 1) / (s - 1))
        mean = np.trapezoid(F, L) / h
        bd = chain.get((k, D), math.sqrt(mean**2 - 1))  # from the mean of F where the file has no row
        a = math.asinh(1 / bd) - w / 2
        C = math.cosh(a) + x * (math.cosh(a + w) - math.cosh(a))
        P = C / np.sqrt(np.maximum(C**2 - 1, 1e-12))
        m1, m2 = (x > 0.25) & (x < 0.6), (x > 0.4) & (x < 0.75)
        rms = lambda m: math.sqrt(np.mean((P[m] - F[m])**2))
        print(D, k, f"{h:.2f} {bd:.3f}{'' if (k, D) in chain else '*'} |", " ".join(f"{np.interp(t, x, P):.3f}" for t in (0.3, 0.5, 0.7)), "|",
              " ".join(f"{np.interp(t, x, F):.3f}" for t in (0.3, 0.5, 0.7)), f"| {rms(m1):.3f} {rms(m2):.3f} | {F[m1].std():.3f}")
print("* b/d taken from the mean of F")
