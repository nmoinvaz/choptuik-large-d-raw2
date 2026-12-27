# starts for lam = 1/gamma between D 74 and 215: a polynomial in 1/(D - 2) through the stored values on both sides
import csv, mpmath as mp
mp.mp.dps = 60
rows = [r for r in csv.DictReader(open("hp/data/gamma_all.csv")) if float(r["D"]) > 34 and r["kind"] in ("dd", "form_s")]
fs = [r for r in rows if r["kind"] == "form_s" and float(r["D"]) <= 2000]; dd = [r for r in rows if r["kind"] == "dd"]
pick = [min(dd, key=lambda r: abs(float(r["D"]) - d)) for d in (36, 40, 44, 48, 52, 56, 61)]
def fit(ps):
    xs = [1 / (mp.mpf(float(p["D"])) - 2) if p["kind"] == "dd" else 1 / (mp.mpf(p["D"]) - 2) for p in ps]; ys = [1 / mp.mpf(p["gamma"]) for p in ps]
    return lambda D: sum(y * mp.fprod((1 / (mp.mpf(D) - 2) - b) / (a - b) for j, b in enumerate(xs) if j != i) for i, (a, y) in enumerate(zip(xs, ys)))
f, g = fit(pick + fs[:8]), fit(pick[1:] + fs[1:9])
for D in "74 78 82 86 90 98 106 114 122 134 146 158 170 184 200 215".split(): print(D, mp.nstr(f(D), 25), mp.nstr(f(D) - g(D), 3))
