#!/usr/bin/env python3
"""forecast.py STORED.csv FLOW.csv: periods of solution 6 at D 7, 6, 5, 4.5, 4 from the ratio to solution 5.

(T6/T5 - 1) = c (T5/T4 - 1), with c = a + b ln(D - 2) fitted at D 10, 8, 7.5 where all are stored."""
import csv, sys
import numpy as np

B = {}
for r in csv.DictReader(open(sys.argv[1])):
    if r["best"] == "1":
        B[int(r["solution"]), float(r["D"])] = float(r["Delta"])
B.setdefault((6, 7.5), 8.699510695158)  # solved on the second grid, not yet in the stored table
fit = [10.0, 8.0, 7.5]
c = [(B[6, D] / B[5, D] - 1) / (B[5, D] / B[4, D] - 1) for D in fit]
b, a = np.polyfit([np.log(D - 2) for D in fit], c, 1)
print("c at D", fit, "=", [round(v, 5) for v in c], f"fit a {a:.5f} b {b:.5f}")
for D in (7.0, 6.0, 5.0, 4.5, 4.0):
    k = a + b * np.log(D - 2)
    ratio = 1 + k * (B[5, D] / B[4, D] - 1)
    print(f"D {D:g}: T5 {B[5, D]:.6f} T6/T5 {ratio:.5f} forecast T6 {ratio * B[5, D]:.4f}")
