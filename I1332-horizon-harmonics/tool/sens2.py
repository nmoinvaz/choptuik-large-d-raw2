"""sens2.py D:M:SOLUTION TABLE EPS HARMONIC: the wave at the horizon with EPS cos(k tau) added to m on the light cone, with the options of the table's row; EPS 0 is the control"""
import csv, math, sys, numpy as np, gmpy2
import outer_patch as o
path, table, eps, k = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]); D, M, s = path.split(":")
row = [r for r in csv.DictReader(open(table)) if r["solution"] == s and abs(float(r["D"]) - float(D)) < 1e-3 and int(r["M"]) == (int(sys.argv[5]) if len(sys.argv) > 5 else int(M))][0]
pts = int(sys.argv[5]) if len(sys.argv) > 5 else 0  # points when the cone data has another number than the row
c = o.Outer(path, int(row["bits"]), None, pts, True, 1); n1 = c.n - 1
if float(eps):
    th = [gmpy2.const_pi() * j / c.M for j in range(c.M)]; c.m0 = c.m0 + np.array([o.mp(eps) * gmpy2.cos(k * t) for t in th], dtype=object)
    B = o.solve(c.P - np.diag(2 * c.m0 * c.m0 + n1), -n1 * o.arr(np.ones(c.M))); c.b0 = 1 / B
r = c.run(int(row["J"]), int(row["Jc"]), float(row["s0"]), float(row["send"]), float(row["tol"]), o.quiet); w, b = math.sqrt(float(r["two_p2"])), math.sqrt(float(row["two_p2"]))
print(f"RESULT solution {s} D {D} M {M} eps {eps} harmonic {k}: wave {w:.6e}, stored {b:.6e}, change/eps {(w - b) / float(eps) if float(eps) else 0:+.2e}, constraint {r['constraint']}, {r['seconds']} s", flush=True)
