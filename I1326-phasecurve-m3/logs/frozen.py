"""rates with the metric's perturbation held at zero: usage frozen.py STATE GRID"""
import sys, time
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/phasecurve/solver/newmath")
import numpy as np
import growth_low_d as g

full_rhs = g.Flow.rhs

def frozen_rhs(f, Z):
    if Z.ndim == 1:
        return full_rhs(f, Z)
    n = f.n
    p, d = g.times(f.p, Z), g.times(f.DX, Z)
    p0 = p[:, 0]
    G = np.exp(f.lnG @ (p0 * p0))
    gm = f.avg @ G
    a = (gm - f.X * gm[-1]) / 2
    m = a[f.shared] < 0
    d[f.shared[m]] = g.times(f.DXi, Z)[m]
    b = (n - 1) * G - n / 2 * gm
    out = 2 * (p0 * b / n + a * d[:, 0]) / gm[-1]
    dN = p[:, 1:] * b[:, None] / n + a[:, None] * d[:, 1:]
    return np.c_[out, 2 * dN / gm[-1]]

path, name = sys.argv[1], sys.argv[2]
grid = g.GRIDS[name]
t = time.time()
o = g.solution(path)
f, H = g.pieces(o.n, o.h, o, grid)
Zs, miss, end = g.factors(f, H, o.h, grid)
H, h = g.closing(f, H, o.h, Zs, end)(H, o.h, miss)
for label, rhs in (("full", full_rhs), ("frozen", frozen_rhs)):
    g.Flow.rhs = rhs
    Zs, miss, end = g.factors(f, H, h, grid)
    E = g.spectrum(f, Zs, h, grid[3], 30)
    print(label, "D", o.D, "h", h, "joints", max(np.abs(v).max() for v in miss), "seconds", round(time.time() - t), flush=True)
    for r, q in E:
        print(label, f"rate {r:+.6f} phase {q / h if abs(q) > 1e-6 and abs(abs(q) - np.pi) > 1e-6 else q:+.6f}", flush=True)
