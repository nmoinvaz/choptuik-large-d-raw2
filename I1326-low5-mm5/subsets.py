# Which points break the smoothness?  Fit every subset of the 11 echoes with k points left out.
from itertools import combinations
from mpmath import mp, mpf, log
exec(open("ratfit.py").read().split("def run(vals):")[0])
full = list(Ds)
var = lambda d: log(d - 3)
for k in (1, 2, 3):
    out = []
    for drop in combinations(full, k):
        Ds = [d for d in full if d not in drop]
        ys = [pts[d] for d in Ds]
        n = len(Ds)
        res = min(rat(ys, m, q, var) for m, q in [(3, 3), (5, 0), (6, 0)] if m + q + 1 <= n - 2)
        out.append((res, drop))
    out.sort()
    print("drop", k, "best:", [(mp.nstr(r, 3), d) for r, d in out[:5]])
