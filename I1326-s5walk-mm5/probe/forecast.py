"""forecast.py: the period of solution 5 at D 5.875 to 4 by two rules, from solutions 3 and 4 and solution 5 above D 6."""
import csv

import numpy as np

ROOT = "/Users/nathan/Worktrees/choptuik-large-d/s5walk/hp/data/"
P = {}
for f, k in (("points_rt_third.csv", 3), ("points_rt_fourth.csv", 4), ("points_rt_fifth.csv", 5)):
    P[k] = {float(r["D"]): float(r["Delta"]) for r in csv.DictReader(open(ROOT + f))}


def at(k, D, n=6):
    """the period of solution k at D by the polynomial in 1/(D - 2) through the n nearest points"""
    near = sorted(P[k], key=lambda x: abs(x - D))[:n]
    x = [1 / (v - 2) for v in near]
    return float(sum(P[k][v] * np.prod([(1 / (D - 2) - b) / (x[i] - b) for j, b in enumerate(x) if j != i]) for i, v in enumerate(near)))


for r in csv.DictReader(open(ROOT + "solutions_all_D.csv")):
    if r["solution"] == "2" and r["source"] == "solver/rt/data/rt_values.csv" and 3.9 < float(r["D"]) < 6.5:
        P.setdefault(2, {})[float(r["D"])] = float(r["Delta"])


def ratio43(D):
    return at(4, D) / at(3, D)


def step43(D):
    return (at(4, D) - at(3, D)) / (at(3, D) - at(2, D))


high = [d for d in sorted(P[5]) if d <= 7]
print("D      P3       P4       rule 1 (ratio)  rule 2 (step)")
for D in (5.875, 5.75, 5.5, 5.25, 5.125, 5, 4.75, 4.5, 4.25, 4):
    p3, p4 = at(3, D), at(4, D)
    r1 = p4 * P[5][6] / at(4, 6) * ratio43(D) / ratio43(6)
    r2 = p4 + (p4 - p3) * (P[5][6] - at(4, 6)) / (at(4, 6) - at(3, 6)) * step43(D) / step43(6)
    print(f"{D:<6} {p3:.4f}  {p4:.4f}  {r1:.4f}         {r2:.4f}")
