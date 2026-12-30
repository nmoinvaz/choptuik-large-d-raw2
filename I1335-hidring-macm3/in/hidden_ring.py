"""The light ring above the merger, as a complex fixed point of the half-echo map; exact on the stored state, nothing extrapolated in D."""
import csv, io, subprocess, sys, time, numpy as np
sys.argv = ["x"]; sys.path.insert(0, "/Users/nathan/Source/choptuik-large-d/solver/newmath")
import light_rays as lr
from numpy.polynomial import chebyshev as C
BG = "/tmp/claude-501/lt/bgcopy/"
FILES = {3.45: "lowDmac15_D3.4500_M160_nq400", 3.475: "lowDmac15_D3.4750_M160_nq400", 3.5: "lift1231_D3.5000_M192_nq240", 3.55: "lowDhm_D3.5500_M96_nq240"}
class CBg(lr.State):
    """the same background at complex x"""
    memo = None
    def coef(s, tau):
        if s.memo is None: s.memo = {}
        k = round(tau, 12)
        if k not in s.memo:
            cf = super().coef(tau); keep = max(8, int(np.nonzero(np.abs(cf).max(0) > 1e-15)[0].max()) + 1); cf = cf[:, :keep]
            d = lambda v: -2 * C.chebder(v); s.memo[k] = (cf[0], cf[1], d(cf[0]), d(d(cf[0])))
        return s.memo[k]
    def eval(s, tau, x):
        a_, c_, d1, d2 = s.coef(tau); u = 1 - 2 * x ** 2
        a, c, aq, aqq = (C.chebval(u, v) for v in (a_, c_, d1, d2)); ax = 2 * x * aq; axx = 2 * aq + 4 * x ** 2 * aqq
        k = s.n - 1; cx = c * k * (a ** 2 - 1) / x; cxx = cx * k * (a ** 2 - 1) / x + c * k * (2 * a * ax / x - (a ** 2 - 1) / x ** 2)
        return a, ax, axx, a * c, ax * c + a * cx, axx * c + 2 * ax * cx + a * cxx
def half(bg, z, n):
    """half-echo map: end point, derivative, angle"""
    T = bg.Delta / 2; h = T / n; z = np.array(z, complex).reshape(2, 1); P = np.eye(2, dtype=complex)[:, :, None]; ang = 0
    def f(t, z, P):
        X, Y, Ph, J = lr.field_y(bg, t, z[0], z[1]); return np.stack([X, Y]), np.einsum("ijb,jkb->ikb", J, P), Ph[0]
    for k in range(n):
        t = k * h; a = f(t, z, P); b = f(t + h / 2, z + h / 2 * a[0], P + h / 2 * a[1]); c = f(t + h / 2, z + h / 2 * b[0], P + h / 2 * b[1]); d = f(t + h, z + h * c[0], P + h * c[1])
        z = z + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]); P = P + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]); ang = ang + h / 6 * (a[2] + 2 * b[2] + 2 * c[2] + d[2])
    return z[:, 0], P[:, :, 0], ang
def newton(bg, z, n=200, it=14):
    z = np.array(z, complex)
    for _ in range(it):
        e, P, ang = half(bg, z, n); F = e - z; dz = np.linalg.solve(P - np.eye(2), -F); s = abs(dz).max(); z = z + dz * min(1, .02 / s)
        if s < 1e-12: break
    e, P, ang = half(bg, z, n); return z, ang, np.trace(P), abs(np.linalg.det(P) - 1), abs(e - z).max()
if __name__ == "__main__":
    t0 = time.time(); bg = CBg(BG + FILES[3.45] + ".npz")
    for g, want in (((.0795003, -.8582), (.996820136, -.251694601)), ((.0947703, -.90298), (.998466144, 4.86620775))):
        z, ang, tr, dt, r = newton(bg, g); print("D 3.45 real ring x %.7f turns %.9f (stored %.9f) trace %.6f (stored %.6f) residual %.0e" % (z[0].real, ang.real / 2 / np.pi, want[0], tr.real, want[1], r))
    print("%.0f s" % (time.time() - t0)); out = {}
    dx, dy, x0, y0, e0 = .00744, .0218, .0909, -.87, 3.475 - 3.46283
    for D in (3.475, 3.5, 3.55):
        bg = CBg(BG + FILES[D] + ".npz"); s = np.sqrt((D - 3.46283) / e0)
        for n in (200, 400):
            z, ang, tr, dt, r = newton(bg, (x0 - 1j * dx * s, y0 + 1j * dy * s) if n == 200 else z, n)
            print("D %.3f steps %d x %.6f%+.6fi y %.5f%+.5fi angle/2pi %.8f%+.8fi trace %.5f%+.5fi det-1 %.0e residual %.0e" % (D, n, z[0].real, z[0].imag, z[1].real, z[1].imag, ang.real / 2 / np.pi, ang.imag / 2 / np.pi, tr.real, tr.imag, dt, r), flush=True)
        out[D] = (bg.Delta / 2, ang, tr); x0, y0, dx, dy, e0 = z[0].real, z[1].real, -z[0].imag, z[1].imag, D - 3.46283
        zr, _, _, _, rr = newton(bg, (z[0].real, z[1].real)); print("   control, real start: x stays real %s, residual %.1e" % (abs(zr[0].imag) < 1e-12, rr))
    np.save("/Users/nathan/Source/choptuik-coordinator-kit/n3/rays/hidden_ring.npy", np.array([[D, *v] for D, v in out.items()]))
    print("%.0f s" % (time.time() - t0))
