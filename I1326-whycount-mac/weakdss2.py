import sys, os
ARGS = sys.argv[1:]; sys.argv = ["x"] + [a for a in ARGS if a.startswith("--")]
W = os.path.expanduser("~/Worktrees/choptuik-large-d/count"); sys.path[:0] = [W + "/solver/newmath"]
import numpy as np, math, time
import growth_low_d as g
class Weak(g.Flow):
    """the tangents are a second scalar that does not act on the metric: G, g and the rays stay those of the solution"""
    def rhs(f, Z):
        if Z.ndim == 1: return super().rhs(Z)
        out = super().rhs(Z[:, 0]); n = f.n; p = f.p @ Z; p0 = p[:, 0]
        G = np.exp(f.lnG @ (p0 * p0)); q = f.avg @ G; a = (q - f.X * q[-1]) / 2
        d = f.DX @ Z[:, 1:]; m = a[f.shared] < 0; d[f.shared[m]] = (f.DXi @ Z[:, 1:])[m]
        b = (n - 1) * G - n / 2 * q
        return np.c_[out, 2 * (p[:, 1:] * b[:, None] / n + a[:, None] * d) / q[-1]]
def weak(path, grid):
    o = g.Rays(path); g.FLOWS.clear(); f, H = g.pieces(o.n, o.h, o, grid); h = o.h
    Zs, miss, end = g.factors(f, H, h, grid); joint = max(np.abs(v).max() for v in miss)
    H, h = g.closing(f, H, h, Zs, end)(H, h, miss)
    for x in f: x.__class__ = Weak
    Zs, miss, end = g.factors(f, H, h, grid); after = max(np.abs(v).max() for v in miss)
    return o, h, joint, after, [(k, g.spectrum(f, Zs, h, k, 14)) for k in [int(v) for v in g.KW.get('keeps', str(grid[3])).split(',')]]
for a in ARGS:
    if a.startswith("--"): continue
    name = g.KW.get("grid", "c"); t = time.time(); o, h, j, k, E = weak(a, g.GRIDS[name])
    print(os.path.basename(a), "D %g h %.6f grid %s joints %.0e %.0e, n/2 = %g, %.0f s" % (o.D, h, name, j, k, o.n / 2, time.time() - t)); [print("   ", k, g.show(e, h), flush=True) for k, e in E]
