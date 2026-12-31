import csv, math, numpy as np
R = "/home/nathan/Worktrees/choptuik-large-d/s5low/hp/data/solutions_all_D.csv"
rows = [r for r in csv.DictReader(open(R)) if r["best"] == "1" and r["D"] != "inf"]
def series(s, lo, hi):
    p = sorted((float(r["D"]), float(r["Delta"])) for r in rows if r["solution"] == str(s) and lo <= float(r["D"]) <= hi)
    return np.array(p)
def w(D): return 2 * math.atanh(1 / math.sqrt(D - 1))
def J(D, Delta): n = D - 2; return n / 2 * (Delta / (2 * w(D)) - 1)
def Delta_of(D, j): n = D - 2; return 2 * w(D) * (1 + 2 * j / n)
if __name__ == "__main__":
    for s in range(1, 6):
        p = series(s, 3, 9)
        print(s, len(p), p[0], p[-1])
    # J of each solution on D = 6 .. 4 where defined
    for D in [7.5, 7, 6.5, 6, 5.75, 5.5, 5.25, 5, 4.75, 4.5, 4.25, 4]:
        out = []
        for s in range(1, 6):
            p = series(s, 3, 12)
            if len(p) and p[0, 0] <= D <= p[-1, 0]:
                # local interpolation in D near D
                k = np.argsort(abs(p[:, 0] - D))[:2]; a, b = sorted(k)
                if abs(p[a, 0] - D) < 1e-9: d = p[a, 1]
                else: d = np.interp(D, p[[a, b], 0], p[[a, b], 1])
                out.append(f"s{s} Delta {d:.6f} J {J(D, d):.4f}")
        print(D, " | ".join(out))
