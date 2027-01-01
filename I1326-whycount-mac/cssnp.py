import sys, math, numpy as np, time
from scipy.special import loggamma
LD = np.longdouble
def back(r, K):
    """coefficients over G_n = 4^n n!"""
    b, k, f, k2 = (np.zeros(K + 1, LD) for _ in range(4)); R, kk = np.zeros(K + 1, LD), np.zeros(K + 1, LD)
    b[0] = 1; r = LD(r); R[0] = r; W = []
    for m in range(K):
        w = np.ones(m + 1, LD)                       # 1 / binomial(m, i)
        for i in range(1, m + 1): w[i] = w[i - 1] * i / (m - i + 1)
        W.append(w)
        k[m] = (w * b[:m + 1] * R[m::-1]).sum(); kk[m] = (1 + 2 * m) * k[m]
        f[m + 1] = (w * b[:m + 1] * kk[m::-1]).sum() / (4 * LD(m + 1) ** 2); R[m + 1] = 2 * (m + 1) * f[m + 1]
        k2[m] = (w * k[:m + 1] * k[m::-1]).sum()
        b[m + 1] = -(w * k2[:m + 1] * b[m::-1]).sum() / (4 * LD(m + 1) ** 2)
    return b, k, f, W
def miss(B, r, nu, K=None):
    """chi_K / (4^K Gamma(K + nu - 1/2 - r^2/2)) for an array of rates"""
    b, _, _, W = B; K = K or len(W); nu = np.asarray(nu, complex).ravel()
    X, Y = np.zeros((K + 1, nu.size), complex), np.zeros((K + 1, nu.size), complex); R, kk = X.copy(), X.copy()
    X[0] = 1; R[0] = nu
    bd = b.astype(float)
    for m in range(K):
        v = (W[m] * b[:m + 1]).astype(float)
        Q = v @ R[m::-1]; kk[m] = (1 + nu + 2 * m) * Q
        X[m + 1] = v @ kk[m::-1] / (4.0 * (m + 1) ** 2); R[m + 1] = (nu + 2 * (m + 1)) * X[m + 1]
    return X[K] * np.exp(loggamma(K + 1.0) - loggamma(K + nu - 0.5 - r * r / 2))
if __name__ == "__main__":
    from flint import arb, acb, ctx
    import css
    ctx.prec = 300; K = 200
    for r in (1.3, 3.0, 4.3, 5.5):
        t = time.time(); B = back(r, K); nu = np.array([0.5, 2 + 1j, 5j, 20j, 3 + 30j, 8 + 0j]); a = miss(B, r, nu); t = time.time() - t
        bb, _, ff = css.back(arb(r), K); e = acb(-0.5) - acb(arb(r) ** 2 / 2)
        for n, v in zip(nu, a):
            x = css.weak(bb, acb(n), K)[K] / css.scale(K, e + acb(n)); x = complex(x); print(r, n, v, abs(v / x - 1))
        print(t)
