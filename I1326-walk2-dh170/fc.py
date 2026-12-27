#!/usr/bin/env python3
"""fc.py SOLUTION D [N]: period at D by the Lagrange polynomial in ln(D - 3) through the N nearest points above (default 5 and 4, both printed)"""
import csv, glob, json, sys
import mpmath as mp
mp.mp.dps = 30
W = "/home/nathan/Worktrees/choptuik-large-d/wip-i1326-walk2"
O = "/home/nathan/Source/out-1326walk2"


def points(k):
    got = {float(r["D"]): mp.mpf(r["Delta"]) for r in csv.DictReader(open(f"{W}/hp/data/solutions_all_D.csv")) if int(r["solution"]) == k and r["best"] == "1"}
    for f in sorted(glob.glob(f"{O}/run/p{k}_points.jsonl")):
        for r in map(json.loads, open(f)):
            if r.get("M_step") is not None and r.get("N_step") is not None and abs(r["M_step"]) < 1e-6 and abs(r["N_step"]) < 1e-6: got[float(r["D"])] = mp.mpf(r["Delta"])
    return got


def forecast(k, D, n):
    got = points(k); near = sorted((d for d in got if d > D), key=lambda d: d - D)[:n]; x = [mp.log(d - 3) for d in near]; t = mp.log(D - 3)
    return sum(got[d] * mp.fprod((t - x[j]) / (x[i] - x[j]) for j in range(len(x)) if j != i) for i, d in enumerate(near)), near


if __name__ == "__main__":
    k, D = int(sys.argv[1]), float(sys.argv[2])
    for n in ([int(sys.argv[3])] if len(sys.argv) > 3 else [5, 4]):
        v, near = forecast(k, D, n); print(f"solution {k} D {D}: {mp.nstr(v, 13)} from {n} points {near}")
