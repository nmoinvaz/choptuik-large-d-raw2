"""diag.py STATE D M N U0: the start's residual by radius and harmonic, and its first Newton step split along the time shift.
Imports log_colloc.py unchanged."""
import importlib.util
import sys

import numpy as np

CODE = "/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-s6-log/solver/inner_conv/log_colloc.py"
spec = importlib.util.spec_from_file_location("lc", CODE)
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)


def shift(s, x):
    """the derivative of the state along theta"""
    y, z, l, w = (v.h for v in s.unpack(x))
    ty, tz, tl = np.zeros_like(y), np.zeros_like(z), np.zeros_like(l)
    for k in range(s.K):
        m = 2 * k + 1
        for f, t in ((y, ty), (z, tz)):
            t[2 * k], t[2 * k + 1] = -m * f[2 * k + 1], m * f[2 * k]
    for i in range(1, s.L, 2):
        m = i + 1
        tl[i], tl[i + 1] = -m * l[i + 1], m * l[i]
    return np.concatenate([ty.ravel(), tz.ravel(), tl, [0.0]])


path, D, M, N, u0 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
s = lc.Log(D, M, N, "1.3", u0, "n1")
x = lc.start(s, path)
s.join(x)
f, J = s.res(x, True)
y, z, l, w = (v.h for v in s.unpack(x))
U = (s.u.h.ravel())
print("start period", s.period(x))
print("Y at the center, harmonics 1 3 5 7 9 (re, im):", " ".join(f"{v:+.3e}" for v in y[:10, 0]))
print("Y largest over radius, harmonics 1 3 5 7 9:", " ".join(f"{np.hypot(y[2 * k], y[2 * k + 1]).max():.2e}" for k in range(5)))
k, m, nf = 2 * s.K, s.N + 1, s.nf
for name, block in (("eq Y", f.h[:nf // 2]), ("eq Z", f.h[nf // 2:nf])):
    a = np.abs(block.reshape(k, m))
    p, h = a.max(0).argmax(), a.max(1).argmax()
    print(f"{name}: largest residual {a.max():.2e} at point {p} (U = {U[p]:.4g}), harmonic {2 * (h // 2) + 1}")
    print("   by point, every 8th: " + " ".join(f"U={U[i]:.2g}:{a[:, i].max():.1e}" for i in range(0, m, 8)))
    print("   by harmonic: " + " ".join(f"{a[2 * j:2 * j + 2].max():.1e}" for j in range(s.K)))
print(f"cone eq: {np.abs(f.h[nf:-1]).max():.2e}, phase: {abs(f.h[-1]):.2e}")
F = lc.Factors(J, 2 * s.K + 30)
d = F.solve(-f).h
t = shift(s, x)
alpha = d @ t / (t @ t)
rest = d - alpha * t
print(F.info)
print(f"first Newton step: largest {np.abs(d).max():.3e}, dw {d[-1]:+.3e}")
print(f"its part along the time shift: theta {alpha:+.3e} rad, largest {np.abs(alpha * t).max():.3e}; the rest: largest {np.abs(rest).max():.3e}")
Jt = (J @ lc.DD((t / np.abs(t).max())[:, None])).h[:, 0]
print(f"J on the unit time shift: field rows {np.abs(Jt[:-1]).max():.2e}, phase row {abs(Jt[-1]):.2e}")
