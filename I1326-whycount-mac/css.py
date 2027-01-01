import sys, math, numpy as np
from flint import arb, acb, ctx
def back(r, K):
    """series in z = s/t^2 of b = 1/c, k = -t D phi, f (phi = -r ln(-t) + f)"""
    b, k, f = [arb(1)], [], [arb(0)]
    for m in range(K):
        R = [r if j == 0 else 2 * j * f[j] for j in range(m + 1)]
        k.append(sum((b[i] * R[m - i] for i in range(m + 1)), arb(0)))
        kk = [(1 + 2 * j) * k[j] for j in range(m + 1)]
        f.append(sum((b[i] * kk[m - i] for i in range(m + 1)), arb(0)) / (m + 1))
        k2 = [sum((k[a] * k[i - a] for a in range(i + 1)), arb(0)) for i in (m,)]
        K2.append(k2[0]) if m else K2.__setitem__(slice(None), k2)
        b.append(-sum((K2[i] * b[m - i] for i in range(m + 1)), arb(0)) / (m + 1))
    return b, k, f
K2 = []
def weak(b, nu, K):
    chi, Q = [acb(1)], []
    for m in range(K):
        R = [(nu + 2 * j) * chi[j] for j in range(m + 1)]
        Q.append(sum((b[i] * R[m - i] for i in range(m + 1)), acb(0)))
        kk = [(1 + nu + 2 * j) * Q[j] for j in range(m + 1)]
        chi.append(sum((b[i] * kk[m - i] for i in range(m + 1)), acb(0)) / (m + 1))
    return chi
def scale(n, e):   # 4^n Gamma(n + e)
    return arb(4) ** n * (acb(n) + e).gamma()
if __name__ == "__main__":
    ctx.prec = 300; K = 160
    for r in (1.0, 1.3, 1.6225220913868299454, 1.9, 2.105483070233741019, 2.3):
        r = arb(r); b, k, f = back(r, K); e = acb(-0.5) - acb(r * r / 2)
        S = [(acb(f[n]) / scale(n, e)).real for n in (K // 2, K)]
        out = []
        for nu in (1e-20,):
            chi = weak(b, acb(nu), K)
            out.append((chi[K] / scale(K, e + nu)).real / nu)
        print(float(r), [float(x) for x in S], "chi/nu * r / S", float(out[0] * r / S[-1]))
