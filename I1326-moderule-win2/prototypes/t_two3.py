import sys
import numpy as np
exec(open('D:/choptuik-moderule-out/t_two2.py').read().split("for k, lams in")[0])
sys.path.insert(0, 'D:/choptuik-moderule-out')
from t_turn import follow
flint.ctx.prec = 1100
def data2(k, lam, t1, t2):
    w, th0, beta, us, c = mk(k)
    cs = R.c_series(k, 600)
    S = R.stokes(acb(str(lam.real), str(lam.imag)), cs, 600)[0]
    c1 = float(cs[1].mid()); lnS = S.log()
    lnS = complex(float(lnS.real.mid()), float(lnS.imag.mid()))
    g = lam - 0.5 - c1
    s1 = lnS1(k, lam, c, us, t1, c1) + g * np.log(2) - np.log(2 * np.pi)
    I0, I1, *_ = action(k, lam, t2, t1)
    return np.exp(lnS - s1), I0 / (2j * np.pi)

chain = [-0.897 + 3.93j, -0.144 + 4.976j, 0.588 + 6.053j]
pts = [-0.897 + 3.93j]
for a, b in zip(chain, chain[1:]):
    pts += [a + 0.5 * (b - a), a + 0.5 * (b - a) + 0.4, a + 0.5 * (b - a) - 0.4, b]
pts += [chain[-1] + 0.25 * (0.73 + 1.08j), chain[-1] + 0.25 * (0.73 + 1.08j) + 0.4]
for lam, t1, t2 in follow(3, pts):
    Rr, nu = data2(3, lam, t1, t2)
    a = A(nu); w, th0, beta, us, c = mk(3)
    print(f"k 3 lam {lam:.3f} nu {nu:.3f} t1 {t1/us:.2f} t2 {t2/us:.2f}  S/S1 {Rr:.4f}  A {a:.4f}  |S/S1/A-1| {abs(Rr / a - 1):.4f}", flush=True)

def Ac(nu):
    n = mp.mpc(nu.real, nu.imag)
    return complex(mp.sqrt(2 * mp.pi) * mp.exp(n * (mp.log(-n) - 1j * mp.pi) - n) * mp.rgamma(0.5 + n))
print("uniform A_c with nu = -nu_script")
for lam, t1, t2 in follow(3, pts):
    Rr, nus = data2(3, lam, t1, t2)
    nu = -nus
    a = Ac(nu)
    print(f"lam {lam:.3f} nu {nu:.3f} S/S1 {Rr:.4f}  A {a:.4f}  |S/S1 - A|/(1+|A|) {abs(Rr - a) / (1 + abs(a)):.4f}", flush=True)
