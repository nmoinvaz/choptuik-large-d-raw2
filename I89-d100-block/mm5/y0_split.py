#!/usr/bin/env python3
"""||X' F|| in H at the D = 100 center: F = A_e(c Z) - Y from the enclosure's exact arrays (200 bits), split into the block (p <= J, |mu| <= M) and the rest. A float64 estimate, no bound."""
import sys, time
import numpy as np
sys.path.insert(0, sys.argv[1]); fields = sys.argv[2]; J, M, M2, Lm, N1, J0 = (int(v) for v in sys.argv[3:9]); sys.argv = sys.argv[:1]
import far_weighted_block as fb, far_weighted_cert as fc, far_weighted_whole as fwh
from flint import arb, acb, ctx
t0 = time.time(); ctx.prec = 200; res = fb._Unpickler(open(fields, "rb")).load(); fl = fb.load_fields(fields); fc.setup(res["N"], res["L"], res["X"], res["SG"]); N, L = res["N"], res["L"]
e = arb(1) / 98; w = arb(res["omega"]); G = fc.fx_mul(res["c"], res["Z"]); Y = res["Y"]; sc = arb(2) ** -fc.PB; F = np.zeros((N + 1, 2 * L + 1), complex)
for p in range(N + 1):
    for i in range(2 * L + 1):
        g = acb(arb(int(G.re[p, i])) * sc, arb(int(G.im[p, i])) * sc); y = acb(arb(int(Y.re[p, i])) * sc, arb(int(Y.im[p, i])) * sc)
        if g == 0 and y == 0: continue
        F[p, i] = complex((((1 + e * (2 * p + 1)) / acb(2 * p + 1, (i - L) * w)) * g - y).mid())
p = np.arange(N + 1)[:, None]; mu = np.abs(np.arange(-L, L + 1))[None, :]; wt = (1 + (p + mu) / J0) ** 2; inb = (p <= J) & (mu <= M); n2 = lambda A: float(np.sqrt((np.abs(A) ** 2).sum()))
print(f"N {N} L {L}: ||F|| {n2(F * wt):.4e}; block {n2(F * wt * inb):.4e}; rest {n2(F * wt * ~inb):.4e}: powers above J {n2(F * wt * (p > J)):.4e}, harmonics above M {n2(F * wt * ((mu > M) & (p <= J))):.4e}; pin {abs(complex(0)):.1e}; {time.time() - t0:.0f} s", flush=True)
for m in (35, 41, 51, 61, 73, 81): print(f"  ||F|| at powers <= J, harmonics above {m}: {n2(F * wt * ((mu > m) & (p <= J))):.3e}")
mt = fb.section(fl, J, M, M2, Lm, N1); W = fwh.Whole(mt, J, M, fwh.wfun("H", 2.0, float(J0))); dag, a = W.block(); X, wB = W.X, W.wB; print(f"n {W.n}, a_dag {dag:.6e}, a {a:.2e}; {time.time() - t0:.0f} s", flush=True)
jr, mr = mt.jr[W.rb], mt.mr[W.rb]; Fb = np.append(F[jr, L + mr], 0.0); XF = X @ Fb; nw = lambda v: float(np.sqrt((np.abs(v * wB) ** 2).sum()))
print(f"block: ||P F|| {nw(Fb):.4e}, ||X' P F|| {nw(XF):.4e} (Y part {nw(np.append(XF[:-1], 0)):.4e}, omega part {abs(XF[-1]):.4e}); a_dag ||P F|| would be {dag * nw(Fb):.3e}")
for q in (0, 30, 60, 80, 90): k = np.append(jr >= q, False); print(f"  rows of P F at powers >= {q}: ||P F|| {nw(Fb * k):.3e}, ||X' of them|| {nw(X @ (Fb * k)):.3e}")
rest = n2(F * wt * ~inb); print(f"||A' F|| estimate (block and rest): {np.hypot(nw(XF), rest):.4e}; {time.time() - t0:.0f} s")
