# where the past light cone of the accumulation point sits in xi = r / (u* - u), from round snapshots:
# B = (1/2r) int_0^r e^gamma dr, gamma = int 4 pi r psi_r^2 dr, and the cone obeys xi = B(xi (u* - u), u)
import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-axicollapse/solver/matter')
from axi_shape import snapshots
ustar = float(sys.argv[2])
keep = []
for u, r, psi, f in snapshots(sys.argv[1]):
    tau = -np.log(ustar - u)
    if tau < 1.5 or tau > float(sys.argv[3]):
        continue
    p = psi[:, 0]
    dp = np.gradient(p, r, edge_order=2)
    dr = np.diff(r)
    g = np.concatenate([[0], np.cumsum(0.5 * dr * 4 * np.pi * (r[1:] * dp[1:] ** 2 + r[:-1] * dp[:-1] ** 2))])
    e = np.exp(g)
    I = np.concatenate([[0], np.cumsum(0.5 * dr * (e[1:] + e[:-1]))])
    B = np.where(r > 0, I / (2 * np.where(r > 0, r, 1)), 0.5)
    keep.append((tau, r / (ustar - u), B))
# integrate dxi/dtau = xi - B backward in tau, which converges to the cone from any start
for start in (0.3, 1.5):
    xi, path = start, []
    for k in range(len(keep) - 1, 0, -1):
        t, x, B = keep[k]
        t0 = keep[k - 1][0]
        h = t - t0
        f = lambda v: v - np.interp(v, x, B)
        mid = xi - 0.5 * h * f(xi)
        xi = xi - h * f(mid)
        path.append((t0, xi))
    print('start', start, ' '.join('%.1f:%.3f' % (t, v) for t, v in path[::12]))
