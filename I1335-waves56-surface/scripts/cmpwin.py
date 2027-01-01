import sys, numpy as np
from numpy.polynomial import chebyshev as C
def load(p):
    z = np.load(p); F = z["F"]; om = float(z["om"]); lo, X = float(z["lo"]), float(z["X"])
    nq, N = F.shape[1] - 1, F.shape[2]
    q = (np.linspace(lo + 0.005, X - 0.005, 15) - lo) / (X - lo)
    W = C.chebvander(1 - 2 * q, nq); V = C.chebvander(np.cos(np.pi * np.arange(nq + 1) / nq), nq)
    v = W @ np.linalg.solve(V, np.fft.rfft(F[2], axis=-1) / N)
    k = np.arange(v.shape[1]); keep = (k % 2 == 0) & (k < 400)
    return (v * np.where(k == 0, 1.0, 2.0))[:, keep], om * k[keep]
A, ka = load(sys.argv[1]); B, kb = load(sys.argv[2])
P = 2 * np.pi / ka[1]
tau = P * np.arange(128) / 128
a = (A @ np.exp(1j * np.outer(ka, tau))).real
miss = lambda s: np.abs((B @ np.exp(1j * np.outer(kb, tau + s))).real - a).max()
sh = P * np.arange(2000) / 2000
best = min(sh, key=miss)
for step in (P / 2000, P / 40000, P / 800000, P / 16000000):
    best = min(best + step * np.linspace(-1, 1, 41), key=miss)
print("period %.10f %.10f, stored time = flow time + %.9f, rho differs by %.1e" % (P, 2 * np.pi / kb[1], best, miss(best)))
