"""Chebyshev coefficients of the centre over the wide box (e in [1/173, 1/98]) from N node solves: where the coefficient norms reach the float64 floor"""
import sys, numpy as np, time, multiprocessing as mp
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
import os
N = int(os.environ["NN"]); NP = int(os.environ["NP"]); sys.argv = sys.argv[:1]
import far_box_pilot as fp, conv
S = "/home/nathan/Source/out-i89box/"; O = S + "partB/pilot/"
files = [S + "states/m33_150.npz", S + "states/m33_130.npz", S + "states/m33_115.npz", S + "partB/box100n/nodes/node6_0.010052535866.npz"]
ea, eb = 1 / 173, 1 / 98; ec, h = (ea + eb) / 2, (eb - ea) / 2
def solve(i):
    s = np.cos(np.pi * (i + 0.5) / N); e = ec + h * s
    xg, dxg, M, J, r0 = fp.poly(files, e + 0j); t = conv.Conv(M, J, r0, e); t0 = time.time(); xs, res, st = t.newton(xg.real)
    print(f"node {i} e {e:.9f} |R| {res:.1e} {time.time() - t0:.0f} s", flush=True); return e, xs, res
if __name__ == "__main__":
    with mp.Pool(NP) as p: out = p.map(solve, range(N))
    es = np.array([o[0] for o in out]); X = np.array([o[1] for o in out]); np.savez(O + f"cheb_wide_{N}.npz", e=es, X=X, res=[o[2] for o in out])
    s = np.array([(e - ec) / h for e in es]); C = np.polynomial.chebyshev.chebfit(s, X, N - 1)
    nk = np.linalg.norm(C, axis=1)
    for k, v in enumerate(nk): print(f"k {k} |c_k| {v:.3e}")
