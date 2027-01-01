import sys, os, time, math, numpy as np
K_, path, taus = int(sys.argv[1]), sys.argv[2], [float(v) for v in sys.argv[3].split(",")]
sys.argv = ["x", "--solver=/Users/nathan/Source/out-repro/in/expert", "--data=/Users/nathan/Source/out-repro/in/solution_harmonics.csv"]
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/repro/solver/newmath"); import restart_harmonics as H, restart_dd
S2 = H.solver()[1]; import cone4d
t0 = time.time(); q = np.load(path); N = int(q["N"]); s = S2.Shoot2(N, 8, 0.0); s.nst = int(q["nst"]); g = restart_dd.Grid(N, float(os.environ["YMAX"]), cone4d.BETA)
x = (q["z"], q["zl"]); res = lambda v: restart_dd.residual(g, v, 8, s.nst); add = lambda v, d: restart_dd.add(v, (d, 0 * d)); R = res(x); svd = None
print("start period %.12f |R| %.2e" % (2 * x[0][-1], np.linalg.norm(R)), flush=True)
for tau in taus:
    fresh = False
    for it in range(20):
        if svd is None: svd = np.linalg.svd(s.F(x[0], jac=True)[1]); fresh = True
        U, sg, Vt = svd; k = int((sg > tau).sum()); inv = lambda r: -(Vt[:k].T @ ((U[:, :k].T @ r) / sg[:k]))
        dz = inv(R); size = np.linalg.norm(dz); a = 1.0
        if size < 1e-10: break
        while a > 1e-3:
            xn = add(x, a * dz); Rn = res(xn)
            if Rn is not None and np.isfinite(Rn).all() and np.linalg.norm(inv(Rn)) < (1 - a / 4) * size: break
            a /= 2
        if a <= 1e-3:
            if fresh: print("  tau %.0e cut %d: no step, size %.1e, five smallest sigma %s" % (tau, len(sg) - k, size, " ".join("%.1e" % v for v in sg[-5:])), flush=True); break
            svd = None; continue
        nxt = np.linalg.norm(inv(Rn)); x, R = xn, Rn; fresh = False
        print("  tau %.0e cut %d it %d period %.12f |R| %.2e step %.1e next/this %.1e factor %g %.0fs" % (tau, len(sg) - k, it, 2 * x[0][-1], np.linalg.norm(R), size, nxt / size, a, time.time() - t0), flush=True)
        np.savez(path.replace(".npz", "_dd.npz"), z=x[0], zl=x[1], N=N, K=8, nst=s.nst)
        if a < 1 or nxt > 0.2 * size: svd = None
        if a == 1 and nxt < 1e-10: break
print("end period %.12f |R| %.2e %.0fs" % (2 * x[0][-1], np.linalg.norm(R), time.time() - t0))
