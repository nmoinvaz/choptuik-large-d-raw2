import csv, numpy as np
R = list(csv.DictReader(open("solver/newmath/chain_finite_rates.csv")))
mine = {(r["solution"], r["m"]): r for r in csv.DictReader(open("solver/newmath/dot_slope.csv")) if r["block"] == "B"}
for k, m in (("5", "0"), ("5", "1"), ("5", "2")):
    pts = [r for r in R if r["solution"] == k and r["m"] == m]
    inf = [r for r in pts if r["D"] == "inf"][0]
    fin = sorted([r for r in pts if r["D"] != "inf"], key=lambda r: -float(r["n"]))
    e = np.array([1 / float(r["n"]) for r in fin])
    y = np.array([float(r["Re"]) - float(inf["Re"]) for r in fin])
    ch = np.array([float(r["change"]) for r in fin])
    V = np.array([e, e**2, e**3, e**4]).T
    w = np.linalg.pinv(V / np.linalg.norm(V, axis=0))[0] / np.linalg.norm(V[:, 0])
    a1 = float(mine[k, m]["a1_re"])
    z = y - a1 * e
    c = np.linalg.lstsq(np.array([e**2, e**3, e**4]).T, z, rcond=None)[0]
    res = z - np.array([e**2, e**3, e**4]).T @ c
    print(k, m, "fit a1", w @ y, "mine", a1, "noise bound", np.sum(np.abs(w) * ch), "w", np.round(w, 0))
    print("  n", np.round(1 / e, 1), "\n  change", ch, "\n  residual with mine", np.array2string(res, precision=1), " c", np.round(c, 1))
