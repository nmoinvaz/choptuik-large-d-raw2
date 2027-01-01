import numpy as np, math
from scipy.special import loggamma
from cssnp import miss
WW = {}
def binw(K):
    if K not in WW:
        L = []
        for m in range(K):
            w = np.ones(m + 1)
            for i in range(1, m + 1): w[i] = w[i - 1] * i / (m - i + 1)
            L.append(w)
        WW[K] = L
    return WW[K]
def back(a, om, K):
    """complex scalar phi = (-t)^(-i om) chi(z), chi(0) = a; coefficients over 4^n n!. c_s = |D phi|^2 c"""
    W = binw(K); b = np.zeros(K + 1); X, k, R, kk = (np.zeros(K + 1, complex) for _ in range(4)); k2 = np.zeros(K + 1); nu = 1j * om
    b[0] = 1; X[0] = a; R[0] = nu * a
    for m in range(K):
        w = W[m]
        k[m] = (w * b[:m + 1] * R[m::-1]).sum(); kk[m] = (1 + nu + 2 * m) * k[m]
        X[m + 1] = (w * b[:m + 1] * kk[m::-1]).sum() / (4 * (m + 1) ** 2); R[m + 1] = (nu + 2 * (m + 1)) * X[m + 1]
        k2[m] = (w * k[:m + 1] * k[m::-1].conj()).sum().real
        b[m + 1] = -(w * k2[:m + 1] * b[m::-1]).sum() / (4 * (m + 1) ** 2)
    return b, k, X, W
def S(B, om, a, nu, K=None):
    """weak-field miss; the exponent of c^2 = 1 + 2 |k0|^2 z is |k0|^2 / 2 = (a om)^2 / 2"""
    return miss(B, abs(a * om), nu, K)
def own(a, om, K):
    B = back(a, om, K); return S(B, om, a, [1j * om])[0]
if __name__ == "__main__":
    import itertools
    from scipy.optimize import fsolve
    K = 200; found = []
    for a, om in itertools.product(np.arange(0.5, 4.1, 0.25), np.arange(0.5, 8, 0.5)):
        g = lambda v: (lambda s: [s.real, s.imag])(own(v[0], v[1], K) / abs(own(a, om, K)))
        try: v, info, ok, _ = fsolve(g, [a, om], full_output=True)
        except Exception: continue
        if ok == 1 and v[0] > 0 and v[1] > 0.05 and not any(abs(v[0] - q[0]) + abs(v[1] - q[1]) < 1e-4 for q in found): found.append(tuple(v)); print(len(found), v, "a om", v[0] * v[1], (v[0] * v[1]) ** 2 / 2, flush=True)
