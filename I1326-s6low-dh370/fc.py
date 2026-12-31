# forecast of solution 6's period at D 7 to 5 from the stored points, written before any solve
import csv
import numpy as np

R = "/home/nathan/Worktrees/choptuik-large-d/s6low/hp/data/"
rows = [r for r in csv.DictReader(open(R + "solutions_all_D.csv")) if r["best"] == "1"]
pts = lambda s: sorted((float(r["D"]), float(r["Delta"])) for r in rows if r["solution"] == str(s))


def lag(P, D, var, k=5):
    """the polynomial in var(D) through the k stored points nearest D in var, at D"""
    near = sorted(P, key=lambda p: abs(var(p[0]) - var(D)))[:k]
    y = 0.0
    for d, v in near:
        for e, _ in near:
            if e != d:
                v *= (var(D) - var(e)) / (var(d) - var(e))
        y += v
    return y


P5, P6 = pts(5), pts(6)
inv = lambda d: 1 / (d - 2)
common = [d for d, _ in P6 if d in dict(P5)]
ratio = [(d, dict(P6)[d] / dict(P5)[d]) for d in common]
print("D with both:", common)
print("D      A: poly in 1/(D-2) of solution 6    B: solution 5 times a ratio poly in 1/(D-2)")
for D in (7, 6.5, 6, 5.5, 5):
    A = lag(P6, D, inv)
    d5 = dict(P5).get(D) or lag(P5, D, inv)
    B = d5 * lag(ratio, D, inv)
    print(f"{D:<5} {A:10.4f} {B:10.4f}   (solution 5 there: {d5:.4f}{'' if D in dict(P5) else ', extrapolated'})")
