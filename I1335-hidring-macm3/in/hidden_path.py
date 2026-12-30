"""How close the complex ring comes to a singular point of the ray equations, and whether bending the time path past it changes the answer."""
import os, sys, numpy as np
sys.path.insert(0, "/Users/nathan/Source/choptuik-coordinator-kit/n3/rays"); import hidden_ring as h
from numpy.polynomial import chebyshev as C
D = float(os.environ["D"]); eta = float(os.environ.get("ETA", "0")); at = float(os.environ.get("AT", "0.5")); n = int(os.environ.get("N", "200"))
Z = {3.475: (.090897 - .007864j, -.88862 + .02396j), 3.5: (.094573 - .014203j, -.89664 + .04453j), 3.55: (.101546 - .023143j, -.90873 + .07807j)}[D]
class B(h.CBg):
    def coef(s, tau):
        if s.memo is None: s.memo = {}
        k = (round(tau.real, 12), round(tau.imag, 12))
        if k not in s.memo:
            Ck = np.where(np.abs(s.Ck) > 1e-13, s.Ck, 0); ph = np.exp(1j * s.om * s.kk * tau)
            cf = .5 * (Ck @ (s.ww * ph) + np.conj(Ck) @ (s.ww / ph)); keep = max(8, int(np.nonzero(np.abs(cf).max(0) > 1e-14)[0].max()) + 1); cf = cf[:, :keep]
            d = lambda v: -2 * C.chebder(v); s.memo[k] = (cf[0], cf[1], d(cf[0]), d(d(cf[0])))
        return s.memo[k]
bg = B(h.BG + h.FILES[D] + ".npz"); T = bg.Delta / 2; W = .12
path = lambda u: T * u + 1j * eta * np.exp(-((u - at) / W) ** 2) * (np.sin(np.pi * u) ** 2 if eta else 0)
def dpath(u, d=1e-5): return (path(min(1, u + d)) - path(max(0, u - d))) / (min(1, u + d) - max(0, u - d))
log = []
def half(bg_, z, n_):
    z = np.array(z, complex).reshape(2, 1); P = np.eye(2, dtype=complex)[:, :, None]; ang = 0; k_ = 1 / n; log.clear()
    def f(u, z, P):
        t = path(u); X, Y, Ph, J = h.lr.field_y(bg, t, z[0], z[1]); q = dpath(u); return q * np.stack([X, Y]), q * np.einsum("ijb,jkb->ikb", J, P), q * Ph[0], J
    for k in range(n):
        u = k * k_; a = f(u, z, P); cf = bg.eval(path(u), z[0]); log.append((u, abs(z[1][0] ** 2 / cf[0][0] ** 2 + 1), abs(a[3]).max(), z[0][0], cf[0][0]))
        b = f(u + k_ / 2, z + k_ / 2 * a[0], P + k_ / 2 * a[1]); c = f(u + k_ / 2, z + k_ / 2 * b[0], P + k_ / 2 * b[1]); d = f(min(1., u + k_), z + k_ * c[0], P + k_ * c[1])
        z = z + k_ / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]); P = P + k_ / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]); ang = ang + k_ / 6 * (a[2] + 2 * b[2] + 2 * c[2] + d[2])
    return z[:, 0], P[:, :, 0], ang
h.half = half; z, ang, tr, dt, r = h.newton(bg, Z, n, 8); w = np.arccos(tr / 2 + 0j)
i = int(np.argmin([v[1] for v in log])); j = int(np.argmax([v[2] for v in log]))
print("D %.3f bend %+.3f at %.2f | turns %.7f%+.7fi trace %.4f%+.4fi |Im w| %.4f det-1 %.0e residual %.0e | smallest |S x|^2 %.4f at u %.3f | largest slope %.1f at u %.3f, x %.3f%+.3fi a %.2f%+.2fi" % (D, eta, at, ang.real / 2 / np.pi, ang.imag / 2 / np.pi, tr.real, tr.imag, abs(w.imag), dt, r, log[i][1], log[i][0], log[j][2], log[j][0], log[j][3].real, log[j][3].imag, log[j][4].real, log[j][4].imag))
