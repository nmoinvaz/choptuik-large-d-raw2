import numpy as np
from numpy.polynomial import chebyshev as C
def load(p):
    z = np.load(p); F = z["F"]; om = float(z["om"]); lo, X = float(z["lo"]), float(z["X"])
    nq, N = F.shape[1] - 1, F.shape[2]
    v = np.linalg.solve(C.chebvander(np.cos(np.pi * np.arange(nq + 1) / nq), nq), np.fft.rfft(F[2], axis=-1) / N)
    k = np.arange(v.shape[1]); keep = (k % 2 == 0) & (k < 400)
    return (v * np.where(k == 0, 1.0, 2.0))[:, keep], om * k[keep], lo, X
def at(w, xs, tau):
    v, k, lo, X = w
    q = (xs - lo) / (X - lo)
    return (C.chebvander(1 - 2 * q, v.shape[0] - 1) @ v @ np.exp(1j * np.outer(k, tau))).real
A = load("C:/Users/nathan/Source/out-waves56/win/s4_4.5_rt_nq160_lo0.06_X0.45.npz")
B = load("C:/Users/nathan/Source/out-waves4/ring/w/s4_D4.5_nq200_lo0.06_X0.45.npz")
P = 2 * np.pi / A[1][1]
tau = P * np.arange(256) / 256
xs = np.array([0.06, 0.08, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45])
d = at(A, xs, tau - 0.419316305) - at(B, xs, tau)
print("shift -0.4193163: max |d| by x:", " ".join("%g:%.1e" % (x, m) for x, m in zip(xs, np.abs(d).max(1))))
h = np.abs(np.fft.rfft(d, axis=1)) / 128
print("harmonics of d at x=0.2:", " ".join("%d:%.0e" % (k, h[4, k]) for k in (0, 1, 2, 3, 5, 10, 20, 40, 80)))
# the best shift at each x
for x in (0.08, 0.2, 0.4):
    a = at(A, np.array([x]), tau)[0]
    best = -0.419316305 * -1
    for step in (1e-5, 1e-6, 1e-7, 1e-8):
        c = best + step * np.linspace(-10, 10, 41)
        best = min(c, key=lambda s: np.abs(at(B, np.array([x]), tau + s)[0] - a).max())
    print("x %.2f: best shift %.9f, miss %.1e" % (x, best, np.abs(at(B, np.array([x]), tau + best)[0] - a).max()))
n = 64
u = np.cos(np.pi * np.arange(n + 1) / n)
xn = 0.06 + 0.39 * (1 - u) / 2
V = C.chebvander(u, n)
for name, w, sh in (("mine", A, -0.419316305), ("stored", B, 0.0)):
    co = np.abs(np.linalg.solve(V, at(w, xn, tau + sh))).max(1)
    print(name, " ".join("%d:%.0e" % (k, co[k]) for k in (0, 5, 10, 15, 20, 25, 30, 40, 50, 64)))
co = np.abs(np.linalg.solve(V, at(A, xn, tau - 0.419316305) - at(B, xn, tau))).max(1)
print("diff  ", " ".join("%d:%.0e" % (k, co[k]) for k in (0, 5, 10, 15, 20, 25, 30, 40, 50, 64)))
