# forecast of solution 6's period at D 7.2, 7.0 and 6.8 from the ratio to solution 5, written before the solves
import csv
import math

R = "/home/nathan/Worktrees/choptuik-large-d/s6low/hp/data/"
rows = [r for r in csv.DictReader(open(R + "solutions_all_D.csv")) if r["best"] == "1"]
pts = lambda s: sorted((float(r["D"]), float(r["Delta"])) for r in rows if r["solution"] == str(s))
var = lambda d: math.log(d - 2)


def lag(P, D, k=5):
    near = sorted(P, key=lambda p: abs(var(p[0]) - var(D)))[:k]
    y = 0.0
    for d, v in near:
        for e, _ in near:
            if e != d:
                v *= (var(D) - var(e)) / (var(d) - var(e))
        y += v
    return y


P5, P6 = pts(5), pts(6)
d5 = lambda D: dict(P5).get(D) or lag([p for p in P5 if p[0] < 12], D)
ratio = [(d, v / d5(d)) for d, v in P6 if d <= 12]
for d, r in ratio[:8]:
    print(f"ratio at {d}: {r:.6f}")
for k in (4, 5, 6):
    print(f"k={k}: " + " ".join(f"D {D}: {d5(D) * lag(ratio, D, k):.5f}" for D in (7.2, 7.0, 6.8)))
