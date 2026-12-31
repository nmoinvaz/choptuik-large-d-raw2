import numpy as np, math
from data import series, J, Delta_of, w
from rules import Jcurve
def Dl(s, D): return Delta_of(D, Jcurve(s, D))
def A_lin(s, D): return Delta_of(D, 2 * Jcurve(s - 1, D) - Jcurve(s - 2, D))
def C_geo(s, D): return Dl(s - 1, D) ** 2 / Dl(s - 2, D)
def A_step_geo(s, D):
    j1, j2, j3 = (Jcurve(s - i, D) for i in (3, 2, 1)); a, b = j2 - j1, j3 - j2
    return Delta_of(D, j3 + b * b / a)
def Dlin(s, D): return 2 * Dl(s - 1, D) - Dl(s - 2, D)
RULES = dict(A_lin=A_lin, A_stepgeo=A_step_geo, C_geo=C_geo, Dlin=Dlin)
if __name__ == "__main__":
    for s, Ds in ((4, (7, 6, 5.5, 5, 4.5, 4, 3.9)), (3, (7, 6, 5.5, 5, 4.5, 4, 3.5, 3.2))):
        print("solution", s)
        for D in Ds:
            t = [v for d, v in series(s, 3, 12) if abs(d - D) < 1e-6]
            t = t[0] if t else Dl(s, D)
            print(D, f"{t:.4f}", " ".join(f"{k} {f(s, D) - t:+.4f}" for k, f in RULES.items()))
