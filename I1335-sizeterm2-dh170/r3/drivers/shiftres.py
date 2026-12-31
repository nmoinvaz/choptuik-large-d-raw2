"""The order 2 residual of the l = 0 (1, 1) solution compared with that of the pure shift direction w (the null vector of the
l = 0 matrix at nu = 0, scaled to carry d bg / d tau), both per unit of the largest node value of the l = 0 solution.
    shiftres.py STATE J WORK GUESS [ku] [tol]"""
import sys, copy
import numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath")
import size_match as sm

state, J, work, guess = sys.argv[1], int(sys.argv[2]), sys.argv[3], complex(sys.argv[4])
ku = int(sys.argv[5]) if len(sys.argv) > 5 else 36
tol = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-10
ch = sm.Chain(state, J, ku, guess, work=work, procs=1, tol=tol)
ch.orders()
ch.round()
ch.second((0,))
o, p0, m = ch.o, ch.P[0], ch.m
delta = 2 * m.lam.real
s = ch.g[(1, 1)][0]
xs = (0.2, 0.4, 0.55, 0.84)
f0 = {}
s0 = sm.sourced0(o, p0, (1, 1), 0.0, fixed=f0)
U, sv, Vh = np.linalg.svd(s0.M)
w = Vh[-1].conj()
scale, miss, miss_all = sm.shift_scale(p0, s0, w, m.xs, p0.bg)
w = scale * w
homog = lambda path: [(x, Y, T) for x, Y, T, _ in path]
yc, _ = sm.unwind(homog(s0.pc), w[:s0.nc])
ys, _ = sm.unwind(homog(s0.ps), -w[s0.nc:])
nodes = {**ys, **yc}
yw = np.array([nodes[x] for x in s.xs])
print("delta", delta, "shift scale", abs(scale), "misfit cone", miss, "all", miss_all, flush=True)
fake = copy.copy(s).bind(p0)
fake.y, fake.bn, fake.nu = yw, np.zeros_like(s.bn), 0.0
for tag, sol in (("solution u (nu = delta)", s), ("shift direction w (nu = 0)", fake)):
    out = sm.check_order2(o, {(1, 1): {0: sol}}, xs, rho=0.005, which=((1, 1),))
    for (x, ab, l), (r, src) in out.items():
        i = int(np.argmin(np.abs(m.xs - x)))
        print("%-28s x %.2f residual %.3e  largest node value of y %.3e  residual per unit %.3e" % (
            tag, x, r, np.abs(sol.y[i]).max(), r / np.abs(sol.y[i]).max()), flush=True)
print("== by row (rho 0.005), l = 0 (1, 1), residual of each row name; the source of the row is the value of the residual of w at nu = 0", flush=True)
if 0: pass
rows_u = sm.check_order2(o, {(1, 1): {0: s}}, xs, rho=0.005, which=((1, 1),), by_row=True)
rows_w = sm.check_order2(o, {(1, 1): {0: fake}}, xs, rho=0.005, which=((1, 1),), by_row=True)
for k in rows_u:
    print("x %.2f row %-6s residual of u %.3e   residual of w (= source) %.3e" % (k[0], k[3], rows_u[k], rows_w[k]), flush=True)
print("== linear part only (no first order mode in the sums): residual of u and of w alone, by row", flush=True)
lu = sm.check_order2(o, {(1, 1): {0: s}}, xs, rho=0.005, which=((1, 1),), by_row=True, lin_only=True)
lw = sm.check_order2(o, {(1, 1): {0: fake}}, xs, rho=0.005, which=((1, 1),), by_row=True, lin_only=True)
for k in lu:
    print("x %.2f row %-6s L u %.3e   L w %.3e   (|u|/|w| %.1f)" % (k[0], k[3], lu[k], lw[k], 481.9), flush=True)
