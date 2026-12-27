"""Forecast of the horizon runs: points, bits, J, steps and seconds on the Python path and on --fast.

Rules of the task: points = c * Delta * (D - 2) (x 1.5 below D 20), digits = 0.92 a + 23, J = 0.88 digits,
bits = 3.33 (digits + 85). The rest comes from the table: steps from a fit to its runs, seconds per work unit from its
bits, and the fast/Python ratio from cmp/scaling*.txt.
usage: forecast.py OUT.csv
"""
import csv, math, sys, numpy as np
W = "/home/nathan/Worktrees/choptuik-large-d/wip-i1332-fast/solver/cauchy/data/cauchy_horizon.csv"
CONE_A = "/home/nathan/Source/out-1332fast/forecast/cone_a.csv"
SCAL = ["/home/nathan/Source/out-1332fast/cmp/scaling.txt", "/home/nathan/Source/out-1332fast/cmp/scaling_wide.txt"]
C = {1: .68, 2: .68, 3: .68, 4: .68, 5: .84, 6: .94, 7: 1.04, 8: 1.15, 9: 1.17, 10: 1.19, 11: 1.23}
tab = [r for r in csv.DictReader(open(W))]
big = [r for r in tab if float(r["seconds"]) >= 60]

def work(M, J, Jc, steps):
    return steps * (4.04 * M * J * J + M * M * J) + 3.5 * M * Jc * Jc + M ** 3 * Jc / 3

bits_ns = []
for r in big:
    w = work(int(r["M"]), int(r["J"]), int(r["Jc"]), int(r["steps"]))
    bits_ns.append((math.log(int(r["bits"])), math.log(float(r["seconds"]) / w * 1e9)))
bx, by = np.array(bits_ns).T
pb = np.polyfit(bx, by, 1)
ns_resid = by - np.polyval(pb, bx)
def ns_per_work(bits):
    return math.exp(np.polyval(pb, math.log(bits)))

X = np.array([[1, math.log(int(r["M"])), math.log(float(r["D"])), math.log(int(r["J"])), math.log(float(r["send"]))] for r in big])
y = np.log([int(r["steps"]) for r in big])
cs = np.linalg.lstsq(X, y, rcond=None)[0]

ratio = {}
for f in SCAL:
    try:
        rows = [l.split() for l in open(f) if l.split() and l.split()[0].isdigit() and len(l.split()) >= 4]
    except FileNotFoundError:
        continue
    for b, m, t in ((int(r[0]), r[1], float(r[2])) for r in rows):
        ratio.setdefault(b, {}).setdefault(m, []).append(t)
ratio = {b: min(v["fast"]) / min(v["py"]) for b, v in sorted(ratio.items()) if "fast" in v and "py" in v}
RB = sorted(ratio)
def fast_ratio(bits):
    if bits > RB[-1]:
        return 1.0
    return float(np.interp(math.log(bits), [math.log(b) for b in RB], [ratio[b] for b in RB]))

cone = list(csv.DictReader(open(CONE_A)))
def series(sol):
    return sorted((float(r["D"]), float(r["Delta"]), float(r["a"])) for r in cone if int(r["solution"]) == sol)

def extrap(sol, D):
    s = series(sol)[-6:]
    d = np.array([x[0] for x in s]); De = np.array([x[1] for x in s]); a = np.array([x[2] for x in s])
    pa = np.polyfit(d, a, 1)
    pd = np.polyfit(1 / d, De, 1)
    return float(np.polyval(pd, 1 / D)), float(np.polyval(pa, D))

def nearest(sol, D):
    rows = [r for r in tab if int(r["solution"]) == sol]
    if not rows:
        rows = tab
    return min(rows, key=lambda r: abs(math.log(float(r["D"]) / D)))

def case(sol, D, Delta, a, label):
    n = D - 2
    pts = C[sol] * Delta * n * (1.5 if D < 20 else 1)
    M = int(math.ceil(pts / 8) * 8)
    digits = 0.92 * a + 23
    J = int(math.ceil(0.88 * digits))
    bits = int(math.ceil(3.33 * (digits + 85)))
    nr = nearest(sol, D)
    Jc = int(round(J * (int(nr["Jc"]) / int(nr["J"]) if int(nr["J"]) > 70 else 4.5)))
    steps = math.exp(cs @ [1, math.log(M), math.log(D), math.log(J), math.log(float(nr["send"]))])
    steps *= 1.0
    py = work(M, J, Jc, steps) * ns_per_work(bits) / 1e9
    fr = fast_ratio(bits)
    return dict(case=label, solution=sol, D=D, Delta=round(Delta, 4), a=round(a, 1), points=M, digits=round(digits), J=J, Jc=Jc,
                bits=bits, limbs=-(-bits // 64), steps=int(steps), python_h=round(py / 3600, 2),
                limbs_ok=(-(-bits // 64) <= 15), fast_h=round(py * fr / 3600, 2), change_pct=round((fr - 1) * 100, 1))

if __name__ == "__main__":
    out = []
    for sol in range(1, 6):
        for D in (200, 300, 500):
            De, a = extrap(sol, D)
            out.append(case(sol, D, De, a, "far"))
    near = [r for r in cone if float(r["a"]) > 150 / 0.92]
    for r in near:
        out.append(case(int(r["solution"]), float(r["D"]), float(r["Delta"]), float(r["a"]), "near3"))
    w = csv.DictWriter(open(sys.argv[1], "w"), fieldnames=list(out[0]), lineterminator="\n")
    w.writeheader(); w.writerows(out)
    print("fit: ns per work = exp(%.3f) bits^%.3f, residual sd of ln %.2f; steps fit %s; ratios %s" % (pb[1], pb[0], ns_resid.std(), np.round(cs, 3), {b: round(v, 3) for b, v in ratio.items()}))
    for o in out:
        print(*o.values())
