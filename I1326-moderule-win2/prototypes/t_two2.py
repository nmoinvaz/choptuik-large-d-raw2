import sys
import numpy as np
exec(open('D:/choptuik-moderule-out/t_two.py').read().split("for lam in (3 + 4j")[0])
import mpmath as mp
from t_wkb import action, agm

def roots_cont(k, lam, c, us, G0, n=60):
    t1 = t2 = None
    for f in np.linspace(0.08, 1, n):
        l = lam * f
        if t1 is None:
            t1 = root(c, l, (1 / G0) / (4 * l), us); t2 = root(c, l, -us * (1 + 4 * l * us / 5), us)
            assert t1 is not None and t2 is not None and abs(t1 - t2) > us, (t1, t2)
            prev = (t1, t2); continue
        a = root(c, l, 2 * t1 - prev[0], us); b = root(c, l, 2 * t2 - prev[1], us)
        prev = (t1, t2); t1, t2 = a, b
    return t1, t2

def data(k, lam):
    w, th0, beta, us, c = mk(k)
    s0 = np.sqrt(1 - np.exp(-2 * th0)); G0 = ((s0 / agm(1.0 + 0j, s0 + 0j)) ** 2).real
    t1, t2 = roots_cont(k, lam, c, us, G0)
    cs = R.c_series(k, 600)
    S = R.stokes(acb(str(lam.real), str(lam.imag)), cs, 600)[0]
    c1 = float(cs[1].mid()); lnS = S.log()
    lnS = complex(float(lnS.real.mid()), float(lnS.imag.mid()))
    g = lam - 0.5 - c1
    s1 = lnS1(k, lam, c, us, t1, c1) + g * np.log(2) - np.log(2 * np.pi)
    I0, I1, *_ = action(k, lam, t2, t1)
    return np.exp(lnS - s1), I0 / (2j * np.pi), t1 / us, t2 / us

def A(nu):
    nu = mp.mpc(nu.real, nu.imag)
    return complex(mp.sqrt(2 * mp.pi) * mp.exp(nu * mp.log(nu) - nu) * mp.rgamma(0.5 + nu))

for k, lams in ((3, [0.2 + 5.5j, 1.0 + 6.5j, 1.5 + 6.9j, -0.5 + 4.4j, 0.9 + 6.0j, 0.3 + 7j]),
                (10, [1 + 9j, 2.5 + 13j, 4 + 15.3j, 5 + 17j, 3 + 17j]),
                (20, [1 + 11j, 3 + 18j, 6 + 25j, 8 + 29j])):
    for lam in lams:
        try:
            Rr, nu, t1, t2 = data(k, lam)
        except Exception as e:
            print(k, lam, "fail", e); continue
        a = A(nu)
        print(f"k {k} lam {lam} nu {nu:.3f} t1 {t1:.2f} t2 {t2:.2f}  S/S1 {Rr:.4f}  A {a:.4f}  |S/S1/A-1| {abs(Rr / a - 1):.4f}", flush=True)
