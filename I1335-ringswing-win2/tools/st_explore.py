import csv, sys, numpy as np
from numpy.polynomial import chebyshev as C
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
import ring_resonance as R
OUT = 'D:/choptuik-ringswing-out'
rows = list(csv.DictReader(open('D:/choptuik-ringswing/solver/newmath/ring_resonance_count.csv', encoding='utf-8')))
def guess(k, D, ray):
    c = [r for r in rows if int(r['solution']) == k and r['pair'] == 'last' and r['ray'] == ray]
    r = min(c, key=lambda r: abs(float(r['D']) - D))
    return float(r['D']), (float(r['x']), float(r['y']))
def walk(sol, D0, z, D, step=0.02):
    d = prev = D0
    while True:
        d = d + np.clip(D - d, -step, step)
        q = R.closed_ray(R.Field(*sol.at(d), 'mean', 1.0), z)
        if q is None:
            step /= 2; d = prev
            if step < 1e-3: return None
            continue
        z = (q['x'], q['y']); prev = d
        if abs(d - D) < 1e-12: return q
def track(sol, D, z, n=800):
    mu, G = sol.at(D); fd = R.Field(mu, G, 'mean', 1.0, nsteps=n)
    h = 2 * np.pi / n; x, y = np.array([z[0]]), np.array([z[1]]); X, Y, F = [], [], []
    def f(j, x, y):
        o = fd.rhs(j, x, y); return o[0], o[1], o[6]
    ph = 0.0
    for i in range(n):
        j = 2 * i; a = f(j, x, y); b = f(j + 1, x + h / 2 * a[0], y + h / 2 * a[1]); c = f(j + 1, x + h / 2 * b[0], y + h / 2 * b[1]); d = f(j + 2, x + h * c[0], y + h * c[1])
        X.append(x[0]); Y.append(y[0])
        x = x + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]); y = y + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]); ph += h / 6 * (a[2] + 2 * b[2] + 2 * c[2] + d[2])[0]
    return mu, G, np.array(X), np.array(Y), float(ph) / 2 / np.pi
def fields(mu, G, x, th):
    """a and its derivatives in tau = mu theta and x at the points (x, th)"""
    coef = R.VINV @ G; k = np.arange(R.NH); w = np.where(k == 0, 1.0, 2.0)
    u = 1 - 2 * x ** 2
    c1, c2 = C.chebder(coef, axis=0), C.chebder(coef, 2, axis=0)
    A = C.chebval(u, coef).T; Au = C.chebval(u, c1).T; Auu = C.chebval(u, c2).T     # (points, NH)
    E = np.exp(1j * np.outer(th, k)) * w
    ev = lambda M, p: ((M * E) * (1j * k / mu) ** p).sum(1).real
    a = ev(A, 0); at = ev(A, 1); att = ev(A, 2); au, aut, auu = ev(Au, 0), ev(Au, 1), ev(Auu, 0)
    ax = -4 * x * au; atx = -4 * x * aut; axx = -4 * au + 16 * x ** 2 * auu
    return a, at, att, ax, atx, axx
def curvature(mu, G, x, th):
    a, at, att, ax, atx, axx = fields(mu, G, x, th)
    ft, fx = at / a, ax / a; ftt = att / a - ft ** 2; ftx = atx / a - ft * fx; fxx = axx / a - fx ** 2
    return (x ** 2 * (ftt + ft + 2 * x * ftx + 2 * x * fx + (x ** 2 - 1) * fxx) - 1) / a ** 2, a
def jacobi(mu, G, X, Y, sign=1.0):
    """trace and rotation of J'' = K J over the track, s the angle"""
    n = len(X); h = 2 * np.pi / n
    th = h * np.arange(n); Q = None
    # midpoint values of the track by cubic interpolation of the periodic sequence
    mid = lambda v: (-np.roll(v, 1) + 9 * v + 9 * np.roll(v, -1) - np.roll(v, -2)) / 16
    def coeffs(x, y, t):
        K, a = curvature(mu, G, x, t); W = np.sqrt(y * y + a * a); return K, mu * a * a / (x * W)
    K0, r0 = coeffs(X, Y, th); Km, rm = coeffs(mid(X), mid(Y), th + h / 2)
    M = np.eye(2); ang = 0.0; prev = 0.0
    for i in range(n):
        j = (i + 1) % n
        def f(K, r, M): return np.array([M[1] * r, sign * K * M[0] * r])
        k1 = f(K0[i], r0[i], M); k2 = f(Km[i], rm[i], M + h / 2 * k1); k3 = f(Km[i], rm[i], M + h / 2 * k2); k4 = f(K0[j], r0[j], M + h * k3)
        M = M + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return M[0, 0] + M[1, 1], K0, r0
if __name__ == '__main__':
    sols = {k: R.Solution(k, OUT + ('/bg/r2' if k < 4 else '/bg/s4low2')) for k in (1, 2, 3, 4)}
    for k in (1, 2, 3):
        for D in (3.4, 3.6):
            if k == 1 and D > 3.45: continue
            for ray in ('fewer turns', 'more turns'):
                D0, z = guess(k, D, ray); q = walk(sols[k], D0, z, D)
                if q is None: print(k, D, ray, 'not found', flush=True); continue
                mu, G, X, Y, turns = track(sols[k], D, (q['x'], q['y']))
                tr, K, r = jacobi(mu, G, X, Y)
                _, a = curvature(mu, G, X, 2 * np.pi * np.arange(len(X)) / len(X))
                st = a * np.sqrt(1 - X ** 2) / X
                print(k, D, ray, 'x %.5f y %.5f turns %.4f rot %.4f tr %.3f jacobi %.3f H %.3f rate %.3f..%.3f static %.3f..%.3f x %.3f..%.3f K %.3f..%.3f wkb %.3f' % (
                    q['x'], q['y'], turns, q['rot'], q['tr'], tr, 2 * np.pi * mu, r.min() / mu, r.max() / mu, st.min(), st.max(), X.min(), X.max(), K.min(), K.max(),
                    np.sum(np.sqrt(np.clip(-K, 0, None)) * r) * 2 * np.pi / len(X) / 2 / np.pi), flush=True)
