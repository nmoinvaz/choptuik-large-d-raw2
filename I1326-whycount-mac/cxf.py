import sys, math, numpy as np
from flint import arb, acb, ctx
ctx.prec = 240
Z, C0 = arb(0), acb(0)
def dot(u, v):  # sum u_i v_(m-i)
    return acb.dot(u, v[::-1]) if hasattr(acb, "dot") else sum((x * y for x, y in zip(u, reversed(v))), C0)
def back(a, om, K):
    b, X, k, R, kk, k2 = [acb(1)], [acb(a)], [], [acb(0, om) * a], [], []
    nu = acb(0, om)
    for m in range(K):
        k.append(dot(b, R)); kk.append((1 + nu + 2 * m) * k[m])
        X.append(dot(b, kk) / (m + 1)); R.append((nu + 2 * (m + 1)) * X[-1])
        k2.append(acb(dot(k, [x.conjugate() for x in k]).real))
        b.append(-dot(k2, b) / (m + 1))
    return b, X
def scale(n, e): return arb(4) ** n * (acb(n) + e).gamma()
def expo(a, om): return acb(-0.5) - acb((arb(a) * arb(om)) ** 2 / 2)
def weak(b, nu, K):
    nu = acb(nu); X, R, kk = [acb(1)], [nu], []
    for m in range(K):
        kk.append((1 + nu + 2 * m) * dot(b[:m + 1], R)); X.append(dot(b[:m + 1], kk) / (m + 1)); R.append((nu + 2 * (m + 1)) * X[-1])
    return X[K]
def own(a, om, K):
    a, om = arb(a), arb(om); X = back(a, om, K)[1]; return X[K] / scale(K, expo(a, om) + acb(0, om))
def num(z): return complex(z)
def newton(a, om, K, n=40, cap=0.05):
    a, om, h = arb(a), arb(om), arb(1e-15)
    for _ in range(n):
        f, fa, fo = own(a, om, K), own(a + h, om, K), own(a, om + h, K)
        fa, fo = (fa - f) / h, (fo - f) / h; det = fa.real * fo.imag - fa.imag * fo.real
        da, do = (-f.real * fo.imag + f.imag * fo.real) / det, (-fa.real * f.imag + fa.imag * f.real) / det
        s = min(1, cap / max(abs(float(da)), abs(float(do)), 1e-300)); a, om = (a + da * s).mid(), (om + do * s).mid()
        if max(abs(float(da)), abs(float(do))) < 1e-13: break
    return a, om, float(det / (abs(fa) * abs(fo))), max(abs(float(da)), abs(float(do)))
if __name__ == "__main__":
    import time
    for g in ((0.71, 3.979), (0.83, 4.42), (0.93, 4.72), (0.98, 5.03), (1.03, 5.25), (1.07, 5.45)):
        t = time.time(); print(*["%d: %.10f %.10f J%+.3f d%.0e;" % ((K,) + tuple(float(x) for x in newton(*g, K))) for K in (80, 120)], "%.1f s" % (time.time() - t), flush=True)
