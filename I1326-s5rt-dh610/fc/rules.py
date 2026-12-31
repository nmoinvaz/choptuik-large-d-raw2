import numpy as np, math
from data import series, J, Delta_of, w
def Jcurve(s, D, k=5, deg=4):
    """J of solution s at D: local polynomial in 1/(D-2) through the k+? nearest stored points"""
    p = series(s, 3, 12)
    x = 1 / (p[:, 0] - 2); j = np.array([J(d, v) for d, v in p])
    idx = np.argsort(abs(x - 1 / (D - 2)))[:k]
    c = np.polyfit(x[idx], j[idx], min(deg, k - 1))
    return np.polyval(c, 1 / (D - 2))
def ruleA(s, D):
    """J of solution s from the three below it: second-difference extrapolation across solutions"""
    j1, j2, j3 = (Jcurve(s - i, D) for i in (3, 2, 1))
    return j3 + (j3 - j2) + ((j3 - j2) - (j2 - j1))   # quadratic extrapolation in the index
def ruleA1(s, D):
    j2, j3 = (Jcurve(s - i, D) for i in (2, 1))
    return j3 + (j3 - j2) + ((j3 - j2) - (j2 - Jcurve(s - 3, D)))*0
def ruleA_lin2(s, D):
    j2, j3 = (Jcurve(s - i, D) for i in (2, 1)); return 2 * j3 - j2
def ruleA_quad(s, D):
    j1, j2, j3 = (Jcurve(s - i, D) for i in (3, 2, 1)); return 3 * j3 - 3 * j2 + j1
def ruleB(s, D, lo=6.0, hi=9.0, deg=3, var="inv"):
    """step J_s - J_{s-1} fitted over [lo,hi] in x and continued to D"""
    p = series(s, lo, hi)
    Ds = p[:, 0]
    st = np.array([J(d, v) - Jcurve(s - 1, d) for d, v in p])
    f = {"inv": lambda d: 1 / (d - 2), "D": lambda d: d, "sq": lambda d: math.sqrt(d - 3)}[var]
    c = np.polyfit([f(d) for d in Ds], st, deg)
    return Jcurve(s - 1, D) + np.polyval(c, f(D))
if __name__ == "__main__":
    for s in (4,):
        print("backtest solution", s)
        for D in (6.0, 5.5, 5.0, 4.5, 4.0, 3.9):
            if s == 4:
                p = series(4, D - 1e-9, D + 1e-9)
            true = [v for d, v in series(s, 3, 12) if abs(d - D) < 1e-9]
            if not true: continue
            t = true[0]
            row = {"A_quad": ruleA_quad(s, D), "A_lin": ruleA_lin2(s, D)}
            for var in ("inv", "D", "sq"):
                for deg in (1, 2, 3):
                    row[f"B_{var}{deg}"] = ruleB(s, D, deg=deg, var=var)
            print(D, f"true {t:.5f}", " ".join(f"{k} {Delta_of(D, v) - t:+.4f}" for k, v in row.items()))
