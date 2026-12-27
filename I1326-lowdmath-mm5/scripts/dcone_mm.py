import sys; sys.path.insert(0, "tool9"); import numpy as np, log_chain as ch, log_colloc as lc
from scipy.interpolate import CubicSpline
f = sys.argv[1]; s = ch.Pieces("12", 65, "3x32+64", "1.3", "0.0414", "n1"); x = lc.start(s, f); s.join(x); y, z, l, w = s.unpack(x)
r = s.res(x); print("residual: fields", np.abs(r.h[:s.nf]).max(), "cone", np.abs(r.h[s.nf:-1])[:6]); q = s.fields(y, z, l); c = q[7].h; u = q[9].h; g = q[10].h
a, ww, Y, Z = lc.series(f); k = min(2 * s.K, Y.shape[1]); uu = np.geomspace(1e-3, 200, 600)
for n in (3000, 12000):
    t = lc.trapezoid_c(s, Y.h[:, :k], Z.h[:, :k], float(a), uu, n); ln = np.log(t)
    e = [CubicSpline(np.log(uu), ln[i])(np.log(u[i, 20:])) - g[i, 20:] for i in range(0, s.G, 30)]; print(n, "largest ln c difference by point", [f"{np.abs(v).max():.1e}" for v in e], "at", [int(np.abs(v).argmax()) for v in e])
lam = lc.cone(s.G, w.h[0], s.n, np.log(lc.center_c(s, Y.h[:, :k], Z.h[:, :k], float(a), uu)), uu); m = (s.PC @ lc.DD(lam)[:, None]).h[:6, 0]; print("l", m, l.h[:6])
