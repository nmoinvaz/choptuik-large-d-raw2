import sys, time, math, numpy as np
K_, N_ = int(sys.argv[1]), int(sys.argv[2]); extra = dict(a.split("=") for a in sys.argv[3:])
sys.argv = ["x", "--solver=/Users/nathan/Source/out-repro/in/expert", "--data=/Users/nathan/Source/out-repro/in/solution_harmonics.csv"]
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/repro/solver/newmath"); import restart_harmonics as H
S2 = H.solver()[1]; t0 = time.time(); period, used, F = H.read(K_); s = S2.Shoot2(N_, 8, 0.0); H.KW.update(extra)
z = H.start(K_, F, used / 2, s); s.setsteps(z, 1.15); R = s.F(z); svd = None; print("start |R| %.2e, %.0fs" % (np.linalg.norm(R), time.time() - t0), flush=True)
for tau in (1e-2, 1e-4, 1e-6, 1e-8, 0.0):
    last = math.inf; fresh = False
    for it in range(12):
        if svd is None:
            U, sg, Vt = np.linalg.svd(s.F(z, jac=True)[1]); svd = (U, sg, Vt); fresh = True
        U, sg, Vt = svd; k = int((sg > tau).sum()); inv = lambda r: -(Vt[:k].T @ ((U[:, :k].T @ r) / sg[:k]))
        dz = inv(R); size = np.linalg.norm(dz); a = 1.0
        if size < 1e-9: break
        while a > 1e-3:
            Rn = s.F(z + a * dz)
            if Rn is not None and np.isfinite(Rn).all() and np.linalg.norm(inv(Rn)) < (1 - a / 4) * size: break
            a /= 2
        if a <= 1e-3:
            if fresh: break
            svd = None; continue
        nxt = np.linalg.norm(inv(Rn)); z, R = z + a * dz, Rn; fresh = False
        print("  tau %.0e cut %d it %d period %.12f |R| %.2e step %.1e next/this %.1e factor %g %.0fs" % (tau, len(sg) - k, it, 2 * z[-1], np.linalg.norm(R), size, nxt / size, a, time.time() - t0), flush=True)
        if a < 1 or nxt > 0.2 * size: svd = None
        if a == 1 and nxt < 1e-9: break
    np.savez("tsvd_%d_%d.npz" % (K_, N_), z=z, zl=0 * z, N=N_, K=8, nst=s.nst)
print("end period %.12f |R| %.2e %.0fs" % (2 * z[-1], np.linalg.norm(R), time.time() - t0))
