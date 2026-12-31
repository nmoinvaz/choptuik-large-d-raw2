import numpy as np, sys
sys.path.insert(0, 'D:/choptuik-moderule-out')
from t_wkb import mk, C_, dC, agm
def newton(c, lam, u, us, other=None):
    for i in range(100):
        f = C_(c, u) - 4 * lam * u
        d = dC(c, u, 1e-6 * us) - 4 * lam
        if other is not None:
            d = d - f / (u - other)     # deflation: derivative of f/(u - other), times (u - other)
        du = -f / d
        if abs(du) > 0.25 * us: du *= 0.25 * us / abs(du)
        u = u + du
        if abs(du) < 1e-12 * us: return u
    raise RuntimeError("no root")
def start(k, lam):
    w, th0, beta, us, c = mk(k)
    s0 = np.sqrt(1 - np.exp(-2 * th0)); G0 = ((s0 / agm(1.0 + 0j, s0 + 0j)) ** 2).real
    t1 = newton(c, lam, (1 / G0) / (4 * lam), us)
    t2 = newton(c, lam, -us * (1 + lam * us), us, other=t1)
    return t1, t2
def follow(k, path, step=0.15):
    """turning points along a polyline in lam; path[0] is well separated"""
    w, th0, beta, us, c = mk(k)
    t1, t2 = start(k, path[0]); out = [(path[0], t1, t2)]
    for a, b in zip(path, path[1:]):
        n = max(1, int(np.ceil(abs(b - a) / step)))
        for i in range(1, n + 1):
            lam = a + (b - a) * i / n
            t1n = newton(c, lam, t1, us, other=t2)
            t2 = newton(c, lam, t2, us, other=t1n)
            t1 = t1n
        out.append((b, t1, t2))
    return out
