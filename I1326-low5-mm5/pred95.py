# What the other points say D 6.5 and 6.9 should be: fits of the 11 echoes without those two.
from mpmath import mp, mpf, log, matrix
exec(open("ratfit.py").read().split("def run(vals):")[0])
var = lambda d: log(d - 3)
use = [d for d in Ds if d not in (6.5, 6.9)]
def val(m, n, D):
    x = [var(mpf(str(d))) for d in use]
    mid, half = (max(x) + min(x)) / 2, (max(x) - min(x)) / 2
    x = [(v - mid) / half for v in x]
    ys = [pts[d] for d in use]
    w = [mpf(1)] * len(x)
    for it in range(12):
        c = lsq([[w[i] * x[i]**k for k in range(m + 1)] + [-w[i] * ys[i] * x[i]**k for k in range(1, n + 1)]
                 for i in range(len(x))], [w[i] * ys[i] for i in range(len(x))])
        w = [1 / abs(1 + sum(c[m + k] * v**k for k in range(1, n + 1))) for v in x]
    t = (var(mpf(str(D))) - mid) / half
    return sum(c[k] * t**k for k in range(m + 1)) / (1 + sum(c[m + k] * t**k for k in range(1, n + 1)))
for D in (6.5, 6.9, 6.0):
    for m, n in [(3, 3), (3, 4), (4, 3), (6, 0), (7, 0)]:
        v = val(m, n, D)
        print(D, "[%d/%d]" % (m, n), mp.nstr(v, 13), "" if D == 6.0 else "solved - fit %s" % mp.nstr(pts[D] - v, 3))
