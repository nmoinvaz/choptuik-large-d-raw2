import sys, csv
import numpy as np
sys.path.insert(0, 'D:/choptuik-moderule/solver/newmath')
sys.path.insert(0, 'D:/choptuik-moderule-out')
import mode_rule as R
import flint
from flint import acb, arb
from t_wkb import mk, root, C_, dC, track
flint.ctx.prec = 500
x, wt = np.polynomial.legendre.leggauss(300)

def turning(k, lam, c, us, G0):
    pts = None
    for f in np.linspace(0.15, 1, 40):
        l = lam * f
        if pts is None:
            t1 = root(c, l, (1 / G0) / (4 * l), us)
            th0 = mk(k)[1]
            y = -4 * l * us
            for i in range(20):
                L = np.log(8 / (th0 * y)); y = -4 * l * us * (np.log(8/th0))**2 / L**2
            t2 = root(c, l, -us * (1 + 4 * l * us), us)
        else:
            t1 = root(c, l, t1, us); t2 = root(c, l, t2, us)
        pts = (t1, t2)
    return pts

def lnS1(k, lam, c, us, t1, c1):
    # int_0^t1 (F + 1/(2u^2) + rho/u) du + 1/(2 t1) - rho ln t1, F = -D + N/D, D = c sqrt(C - 4 lam u)/(2 u^2); u = t1 (1 - tau^2)
    tau = (x + 1) / 2; wtau = wt / 2
    # go from 0 to t1: tau from 1 to 0
    u = t1 * (1 - tau ** 2); du = 2 * tau * t1 * wtau
    order = np.argsort(np.abs(u))
    uu = u[order]; dd = du[order]
    h = 1e-6 * us
    cc = c(uu)
    Cu = cc ** 2
    r = np.sqrt(C_(c, uu) - 4 * lam * uu)
    r = track(r, 1.0)
    C1 = dC(c, uu, h)
    D = cc * r / (2 * uu * uu)
    sig = Cu / (2 * uu * uu) - lam / uu
    sigp = C1 / (2 * uu * uu) - Cu / uu ** 3 + lam / uu ** 2
    a11 = 3 / (2 * uu) - C1 / (2 * Cu)
    a01 = lam * (1 - uu * C1 / Cu) / (4 * uu * uu)
    N = sigp + a11 * sig + 2 * a01
    F = -D + N / D
    rho = 0.5 + c1 - lam
    reg = F + 1 / (2 * uu * uu) + rho / uu
    I = np.sum(reg * dd)
    return I + 1 / (2 * t1) - rho * np.log(t1)

# calibrate the constant with c = 1
def constant(lam):
    one = lambda u: np.ones_like(u) if hasattr(u, 'shape') else 1.0 + 0j
    t1 = 1 / (4 * lam)
    v = lnS1(3, lam, one, 1.0, t1, 0.0)
    g = lam - 0.5
    exact = complex(acb(2) ** (acb(lam.real, lam.imag) - 1) * acb(lam.real, lam.imag).rgamma() / arb.pi().sqrt()) if False else None
    S = acb(2) ** (acb(str(lam.real), str(lam.imag)) - 1) * acb(str(lam.real), str(lam.imag)).rgamma() / arb.pi().sqrt()
    lnS = complex(float(S.log().real.mid()), float(S.log().imag.mid()))
    d = lnS - (v + g * np.log(2))
    return d

for lam in (3 + 4j, 6 + 8j, 12 + 16j, 24 + 32j):
    d = constant(lam)
    print(lam, "const", d, "exp", np.exp(d))

def ratio(k, lam, sheet=1):
    w, th0, beta, us, c = mk(k)
    G0 = complex((np.sqrt(1 - np.exp(-2 * th0)) / __import__('t_wkb').agm(1.0 + 0j, np.sqrt(1 - np.exp(-2 * th0)) + 0j)) ** 2).real
    t1, t2 = turning(k, lam, c, us, G0)
    cs = R.c_series(k, 600)
    S = R.stokes(acb(str(lam.real), str(lam.imag)), cs, 600)[0]
    c1 = float(cs[1].mid())
    lnS = S.log()
    lnS = complex(float(lnS.real.mid()), float(lnS.imag.mid()))
    v1 = lnS1(k, lam, c, us, t1, c1)
    g = lam - 0.5 - c1
    s1 = v1 + g * np.log(2) - np.log(2 * np.pi)
    Rr = np.exp(lnS - s1)
    mid, half = (t2 + t1) / 2, (t1 - t2) / 2
    from t_wkb import action
    I0, I1, *_ = action(k, lam, t2, t1)
    nu = I0 / (2j * np.pi)
    return Rr, nu, t1, t2

for k, lams in ((3, [0.2 + 5.5j, 1.0 + 6.5j, 1.5 + 6.9j, -0.5 + 4.4j, 3 + 9j, 6 + 14j]), (6, [1 + 9j, 2.5 + 11j, 6 + 20j])):
    for lam in lams:
        Rr, nu, t1, t2 = ratio(k, lam)
        e = np.exp(2j * np.pi * nu)
        print(f"k {k} lam {lam} nu {nu:.4f}  S/S1 {Rr:.5f}  1+e^(2 pi i nu) {1 + e:.5f}  1+e^(-2 pi i nu) {1 + 1 / e:.5f}")
