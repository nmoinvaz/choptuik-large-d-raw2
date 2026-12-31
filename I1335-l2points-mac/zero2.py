"""where the second two-lobed and three-lobed shapes cross zero: straight line, parabola and cubic through the nearest solved points"""
import csv, numpy as np
T = {}
for f in ("rates", "m2"):
    for r in csv.DictReader(open(f"/tmp/claude-501/lt/sw_{f}.csv")):
        if r["physical"] == "1" and not r["mutate"] and r["converged"] == "1": T.setdefault((int(r["l"]), round(float(r["D"]), 3)), set()).add((round(float(r["re"]), 6), round(float(r["im_folded"]), 5)))
for l in (2, 3, 4, 6):
    for rank in (0, 1):
        p = sorted((D, sorted(v, reverse=True)[rank]) for (l_, D), v in T.items() if l_ == l and len(v) > rank)
        if len(p) < 3: continue
        q = sorted(p, key=lambda t: abs(t[1][0]))[:4]; out = []
        for n in (2, 3, 4):
            if len(q) < n: break
            c = np.polyfit([a - 3.5 for a, _ in q[:n]], [b[0] for _, b in q[:n]], n - 1); r = [z.real + 3.5 for z in np.roots(c) if abs(z.imag) < 1e-9]; out.append(min(r, key=lambda z: abs(z - q[0][0])) if r else float("nan"))
        lo, hi = p[0], p[-1]; sg = [b[0] > 0 for _, b in p]
        print(f"l {l} shape {rank + 1}: solved {lo[0]}..{hi[0]}, sign change inside: {any(sg) and not all(sg)}; zero (2, 3, 4 points) " + " ".join(f"{z:.4f}" for z in out) + "; nearest " + ", ".join(f"{a}: {b[0]:+.4f}" for a, b in q[:3]))
