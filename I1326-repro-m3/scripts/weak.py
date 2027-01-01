import sys, os, time, math
import numpy as np
W = "/Users/nathan/Worktrees/choptuik-large-d/repro/solver/newmath"; I = "/Users/nathan/Source/out-repro/in"
sys.path[:0] = [W, I + "/expert"]; os.environ["YMAX"] = "1.25"
import shoot2, restart_dd
t0 = time.time(); q = np.load(sys.argv[1]); N, K = int(q["N"]), int(q["K"]); s = shoot2.Shoot2(N, K, 0.0); z, zl = q["z"], q["zl"]; s.nst = int(q["nst"])
R, J = s.F(z, jac=True); print("jac", J.shape, f"{time.time()-t0:.0f}s", flush=True)
U, sg, Vt = np.linalg.svd(J); np.savez(sys.argv[2], U=U, sg=sg, Vt=Vt, R=R)
print("sigma max %.3e, smallest 12:" % sg[0], " ".join("%.2e" % v for v in sg[-12:]), flush=True)
print("below 1e-6/-8/-10/-11/-12/-13:", [int((sg < 10.0**-e).sum()) for e in (6,8,10,11,12,13)], f"{time.time()-t0:.0f}s", flush=True)
import cone4d
g = restart_dd.Grid(N, 1.25, cone4d.BETA)
eps = 1e-10
def res(v):
    return restart_dd.residual(g, restart_dd.add((z, zl), (v, 0 * v)), K, s.nst)
for i in (1, 2, 5, 12, 30):
    v, u, sv = Vt[-i], U[:, -i], sg[-i]
    fd = (res(eps * v) - res(-eps * v)) / (2 * eps)
    print(f"direction -{i}: float64 sigma {sv:.3e}, double-double u.Jv {u @ fd:+.3e}, |Jv - sigma u| {np.linalg.norm(fd - sv * u):.2e}, {time.time()-t0:.0f}s", flush=True)
