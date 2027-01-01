import sys, math, numpy as np
from flint import arb, acb, ctx
ctx.prec = 500
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/count/solver/newmath"); A = sys.argv; sys.argv = ["x"]
import no_echo as ne
sys.argv = A
Z = acb(0)
def dot(u, v): return sum((x * y for x, y in zip(u, v)), Z)
class Back:
    def __init__(s, n, r, K):
        c, E, O = ne.center(n, arb(r), K); s.n, s.K = n, K; s.c = [acb(v) for v in c]; s.G = [2 * k * v for k, v in enumerate(s.c)]; s.cr, s.Gr = s.c[::-1], s.G[::-1]
    def late(s, lam, K=None):
        K, n = K or s.K, s.n; lam = acb(lam); e, o, he, ho, L = [Z], [acb(1)], [Z], [Z], s.K
        for k in range(1, K):
            cr, Gr = s.cr[L - 1 - k:L - 1], s.Gr[L - 1 - k:L - 1]        # c_k ... c_1
            v = ((2 * k - 1 + lam) * o[k - 1] - dot(he, cr) - dot(e, Gr)) / (2 * k + n - 1); e.append(v); he.append((2 * k + n - 1) * v)
            w = ((2 * k + lam) * v - dot(ho, cr) - dot(o, Gr)) / (2 * k); o.append(w); ho.append(2 * k * w)
        return o[-1]
def wind(f, pts, lim=0.9):
    pts = list(pts); v = [f(p) for p in pts]; pts.append(pts[0]); v.append(v[0]); i = tot = 0
    while i < len(pts) - 1:
        d = float((v[i + 1] / v[i]).arg())
        if abs(d) > lim and abs(pts[i + 1] - pts[i]) > 1e-7: m = (pts[i] + pts[i + 1]) / 2; pts.insert(i + 1, m); v.insert(i + 1, f(m))
        else: tot += d; i += 1
    return tot / 2 / math.pi
def box(x0, x1, y, n=14):
    c = [x0 - 1j * y, x1 - 1j * y, x1 + 1j * y, x0 + 1j * y]; return [z for p, q in zip(c, c[1:] + c[:1]) for z in np.linspace(p, q, n, endpoint=False)]
if __name__ == "__main__":
    for D in (12, 7, 5, 4):
        n = D - 2; K = 110 if D > 6 else 140; R = [float(x) for x in ne.roots(n, K, 5, top=math.sqrt(n) - 0.02)]
        for j, r in enumerate(R):
            out = []
            for q, x0 in ((r, 0.02),) + (((r + R[j + 1]) / 2, 0.0),) * (j + 1 < len(R)):
                B = Back(n, q, K); out.append(round(wind(lambda z: B.late(z), box(x0, 5, 7)), 3))
            print(f"D {D} index {j} r {r:.6f} weak growing {out[0]}, halfway to the next {out[1:]}", flush=True)
