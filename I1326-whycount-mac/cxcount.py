import numpy as np, sys, math
from flint import acb, arb
from cxf import back, weak, scale, expo, newton
def V(b, a, om, nu, K):
    """weak-field miss without its zero at 0, over the flat one"""
    nu = acb(nu if abs(nu) > 1e-12 else 1e-12); e = expo(a, om) + nu
    return complex(weak(b, nu, K) / scale(K, e) / nu * 2 * (nu / 2 + 1).gamma() * ((nu + 1) / 2).gamma())
def wind(b, a, om, corners, K, n=10, lim=1.0):
    pts = [c for p, q in zip(corners, corners[1:] + corners[:1]) for c in np.linspace(p, q, n, endpoint=False)]
    v = [V(b, a, om, p, K) for p in pts]; i, tot, cnt = 0, 0.0, len(pts)
    pts.append(pts[0]); v.append(v[0])
    while i < len(pts) - 1:
        d = np.angle(v[i + 1] / v[i])
        if abs(d) > lim and abs(pts[i + 1] - pts[i]) > 1e-9:
            m = (pts[i] + pts[i + 1]) / 2; pts.insert(i + 1, m); v.insert(i + 1, V(b, a, om, m, K)); cnt += 1
        else: tot += d; i += 1
    return tot / 2 / math.pi, cnt
def count(a, om, K, x0=1e-3):
    b = back(a, om, K)[0]; h = float(a * om) ** 2 / 2
    x1, y = h / 2 + 4, 3 * float(om) + 8
    return wind(b, a, om, [x0 - 1j * y, x1 - 1j * y, x1 + 1j * y, x0 + 1j * y], K)
if __name__ == "__main__":
    K = 160
    for m, g in enumerate(((0.7098, 3.979), (0.8396, 4.5125), (0.903, 4.96), (0.95006, 5.3466), (0.9808, 5.6963), (1.007, 6.02), (1.028, 6.32))):
        a, om, J, d = newton(*g, K)
        if d > 1e-12: print(m, "no", float(a), float(om)); continue
        r = count(a, om, K, 0.01)
        print(m, "%.9f %.9f half mean F^2 %.4f" % (float(a), float(om), float(a * om) ** 2 / 2), "orientation %+.3f" % J, "zeros with growth > 0.01: %.4f (%d points)" % r, flush=True)
