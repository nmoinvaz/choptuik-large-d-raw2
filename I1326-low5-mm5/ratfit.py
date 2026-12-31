# Is the set of solved echoes one smooth function of D?  Rational and power fits of walk.jsonl's taken records, in mpmath.
# python ratfit.py [--mutate=bump]   (bump adds 1e-6 to the D 6.6 echo: the best fit must get worse; exit 1 if it does not)
import json, sys
from mpmath import mp, mpf, matrix, log
mp.dps = 60
pts = {}
for line in open("walk/walk.jsonl"):
    r = json.loads(line)
    if r.get("taken") and r.get("M") == 96 and r.get("tag") == "":
        pts[r["D"]] = r["Delta"]
pts = {float(k): mpf(str(v)) for k, v in pts.items()}
Ds = sorted(pts)

def lsq(A, b):
    A, b = matrix(A), matrix(b)
    return mp.qr_solve(A, b)[0]

def rat(ys, m, n, var):
    x = [var(mpf(str(d))) for d in Ds]
    mid, half = (max(x) + min(x)) / 2, (max(x) - min(x)) / 2
    x = [(v - mid) / half for v in x]
    w = [mpf(1)] * len(x)
    best = None
    for it in range(12):
        c = lsq([[w[i] * x[i]**k for k in range(m + 1)] + [-w[i] * ys[i] * x[i]**k for k in range(1, n + 1)]
                 for i in range(len(x))], [w[i] * ys[i] for i in range(len(x))])
        p = [sum(c[k] * x[i]**k for k in range(m + 1)) for i in range(len(x))]
        q = [1 + sum(c[m + k] * x[i]**k for k in range(1, n + 1)) for i in range(len(x))]
        res = max(abs(p[i] / q[i] - ys[i]) for i in range(len(x)))
        if best is None or res < best:
            best = res
        w = [1 / abs(v) for v in q]
    return best

def run(vals):
    ys = [vals[d] for d in Ds]
    out = []
    for name, var in [("D", lambda d: d), ("1/D", lambda d: 1 / d), ("1/(D-3)", lambda d: 1 / (d - 3)),
                      ("log(D-3)", lambda d: log(d - 3))]:
        for m, n in [(5, 0), (6, 0), (7, 0), (8, 0), (3, 3), (4, 3), (3, 4), (4, 4)]:
            out.append((rat(ys, m, n, var), name, m, n))
    return sorted(out, key=lambda t: t[0])

print(len(Ds), "points", Ds)
base = run(pts)
for res, name, m, n in base[:8]:
    print("%-9s [%d/%d] params %d max|res| %s" % (name, m, n, m + n + 1, mp.nstr(res, 3)))
for params in (6, 7, 8, 9):
    t = [t for t in base if t[2] + t[3] + 1 == params][0]
    print("best with %d parameters: %s [%d/%d] %s" % (params, t[1], t[2], t[3], mp.nstr(t[0], 3)))
if "--mutate=bump" in sys.argv:
    bumped = dict(pts)
    bumped[6.6] += mpf("1e-6")
    a = [t for t in base if t[2] + t[3] + 1 <= 8][0][0]
    b = [t for t in run(bumped) if t[2] + t[3] + 1 <= 8][0][0]
    print("8 parameters: %s, bumped %s" % (mp.nstr(a, 3), mp.nstr(b, 3)))
    if b <= 2 * a:
        print("FAIL: the fit does not see a 1e-6 bump")
        sys.exit(1)
