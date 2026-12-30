# forecast of solution 5's echo at D 5 from the steps between solutions 1 to 4, written before any solve
import csv
import numpy as np

R = "/Users/nathan/Worktrees/choptuik-large-d/low5/hp/data/"
rows = list(csv.DictReader(open(R + "solutions_all_D.csv")))
best = lambda s, D: next(float(r["Delta"]) for r in rows if r["solution"] == str(s) and r["D"] == D and r["best"] == "1")
def fit(path, sol, D):
    """the polynomial in 1/D through the 5 nearest stored points"""
    P = [(float(r["D"]), float(r["Delta"])) for r in csv.DictReader(open(path)) if r["solution"] == str(sol)]
    near = sorted(P, key=lambda p: abs(1 / p[0] - 1 / D))[:5]
    y = 0.0
    for d, v in near:
        for e, _ in near:
            v *= (1 / D - 1 / e) / (1 / d - 1 / e) if e != d else 1
        y += v
    return y

at5 = [best(s, "5") for s in (1, 2, 3, 4)]
at625 = [best(1, "6.25"), best(2, "6.25"), fit(R + "points_rt_third.csv", 3, 6.25), fit(R + "points_log_s4.csv", 4, 6.25), best(5, "6.25")]
for name, v in (("D 5", at5), ("D 6.25", at625)):
    print(name, " ".join(f"{x:.6f}" for x in v), "steps", " ".join(f"{x:.6f}" for x in np.diff(v)))
s34, s34q, s45q = at5[3] - at5[2], at625[3] - at625[2], at625[4] - at625[3]
A = at5[3] + s34
B = at5[3] + s34 * s45q / s34q
print(f"rule A (the last step again): {A:.4f}; at D 6.25 it gives {at625[3] + s34q:.4f} for {at625[4]:.4f}, off {at625[3] + s34q - at625[4]:+.4f}")
print(f"rule B (the ratio of the last two steps taken from D 6.25, {s45q / s34q:.6f}): {B:.4f}")
