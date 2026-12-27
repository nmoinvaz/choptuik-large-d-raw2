#!/usr/bin/env python3
"""refine.py INNER_CONV F90.pkl CENTER.npz OUT.npz [STEPS]: Newton steps on the D = 100 center with the residual in 200 bits and the inverse of its full block (73 harmonics) in float64;
prints ||A' F|| in H (J0 90) for the certificate's block of 33 harmonics at every step, an estimate, no bound. The center stays a float64 file."""
import sys, time
import numpy as np
sys.path.insert(0, sys.argv[1]); fields, src, dst = sys.argv[2:5]; steps = int(sys.argv[5]) if len(sys.argv) > 5 else 3; sys.argv = sys.argv[:1]
import far_weighted_block as fb, far_weighted_cert as fc, far_weighted_whole as fwh
from flint import arb, acb, ctx
t0 = time.time(); ctx.prec = 200; J, J0, N, L = 90, 90.0, 96, 130; say = lambda s: print(f"[{time.time() - t0:.0f} s] {s}", flush=True)
fl = fb.load_fields(fields); inv = {}
for M, M2, Lm in ((33, 35, 110), (73, 75, 130)):
    mt = fb.section(fl, J, M, M2, Lm, 94); W = fwh.Whole(mt, J, M, fwh.wfun("H", 2.0, J0)); rb = W.rb; jr, mr = mt.jr[rb].copy(), mt.mr[rb].copy(); n = len(rb); Mx = np.zeros((n + 1, n + 1), complex)
    Mx[np.arange(n), np.arange(n)] = 1; cid = {(int(q), int(v)): i for i, (q, v) in enumerate(zip(*mt.cols))}
    for k in range(n): col = cid[(int(jr[k]), abs(int(mr[k])))]; Mx[:n, k] -= mt.V[rb, col] if mr[k] > 0 else mt.V[W.flip[rb], col].conj()
    Mx[:n, n] = -mt.V[rb, -1]; Mx[n, np.nonzero((jr == 0) & (np.abs(mr) == 1))[0]] = 1; X = np.linalg.inv(Mx)
    inv[M] = (X, jr, mr, np.append(W.wr[rb], 1.0)); say(f"block of {M} harmonics: n {n}, |1 - X M| {np.abs(np.eye(n + 1) - X @ Mx).max():.1e}, |M| {np.abs(Mx).max():.1e}, |X| {np.abs(X).max():.1e}"); del mt, W, Mx
p = np.arange(N + 1)[:, None]; mu = np.abs(np.arange(-L, L + 1))[None, :]; wt = (1 + (p + mu) / J0) ** 2; sc = arb(2) ** -fc.PB; z = dict(np.load(src)); x = z["x"].copy(); n2 = lambda A: float(np.sqrt((np.abs(A) ** 2).sum()))
for it in range(steps + 1):
    z["x"] = x; np.savez(dst, **z); fc.setup(N, L, 1.02, 0.2); ct = fc.Center(dst, N, L); res = fc.solve_fields(ct, tol=1e-26, verbose=False); G = fc.fx_mul(res["c"], res["Z"]); Y = res["Y"]; w = arb(ct.omega); F = np.zeros((N + 1, 2 * L + 1), complex)
    for a in range(J + 1):
        for i in range(2 * L + 1):
            g = acb(arb(int(G.re[a, i])) * sc, arb(int(G.im[a, i])) * sc); y = acb(arb(int(Y.re[a, i])) * sc, arb(int(Y.im[a, i])) * sc)
            if not (g == 0 and y == 0): F[a, i] = complex((((1 + ct.e * (2 * a + 1)) / acb(2 * a + 1, (i - L) * w)) * g - y).mid())
    X, jr, mr, wB = inv[33]; Fb = np.append(-F[jr, L + mr], 0.0); XF = X @ Fb; inb = (p <= J) & (mu <= 33); rest = n2(F * wt * ~inb); nb = n2(XF * wB); K = int(z["M"]) + 1
    say(f"step {it}: ||F|| {n2(F * wt):.3e}; ||X' P F|| {nb:.3e} (omega {abs(XF[-1]):.2e}), rest {rest:.3e}; ||A' F|| {np.hypot(nb, rest):.3e}")
    if it == steps: break
    X, jr, mr, wB = inv[73]; d = X @ np.append(-F[jr, L + mr], 0.0); say(f"        full step {n2(d * wB):.3e}, omega part {d[-1]:.3e}")
    xx = x[:-1].reshape(J + 1, K // 2, 2).copy(); f = (float(z["rho"]) / 0.04) ** np.arange(J + 1)
    for k in np.nonzero(mr > 0)[0]: xx[jr[k], (mr[k] - 1) // 2] -= f[jr[k]] * np.array([d[k].real, d[k].imag])
    x = np.append(xx.ravel(), x[-1] - d[-1].real)
say("saved " + dst)
