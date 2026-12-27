"""least-squares fit of ln(steps) against ln M, ln D, ln J, per run of the table (runs of 60 s or more); prints the fit and its spread"""
import csv, numpy as np
rows = [r for r in csv.DictReader(open("/home/nathan/Worktrees/choptuik-large-d/wip-i1332-fast/solver/cauchy/data/cauchy_horizon.csv")) if float(r["seconds"]) >= 60]
X = np.array([[1, np.log(int(r["M"])), np.log(float(r["D"])), np.log(int(r["J"])), np.log(float(r["send"]))] for r in rows])
y = np.log([int(r["steps"]) for r in rows])
c, res, *_ = np.linalg.lstsq(X, y, rcond=None)
e = y - X @ c
print("ln steps = %.3f + %.3f ln M + %.3f ln D + %.3f ln J + %.3f ln send" % tuple(c))
print("runs", len(rows), "rms of ln", e.std(), "max |e|", abs(e).max())
for s in range(1, 12):
    v = [int(r["steps"]) / int(r["M"]) for r in rows if int(r["solution"]) == s]
    if v: print("solution", s, "runs", len(v), "steps per point: median %.1f min %.1f max %.1f" % (np.median(v), min(v), max(v)))
