"""The residual of the l = 0 (1, 1) solution u and of the shift direction w with the first order mode left out of the sums.
    shiftlin.py STATE J WORK GUESS [ku] [tol]"""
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
print("== linear part only (no first order mode in the sums): residual of u and of w alone, by row", flush=True)
lu = sm.check_order2(o, {(1, 1): {0: s}}, xs, rho=0.005, which=((1, 1),), by_row=True, lin_only=True)
lw = sm.check_order2(o, {(1, 1): {0: fake}}, xs, rho=0.005, which=((1, 1),), by_row=True, lin_only=True)
for k in lu:
    print("x %.2f row %-6s L u %.3e   L w %.3e   (|u|/|w| %.1f)" % (k[0], k[3], lu[k], lw[k], 481.9), flush=True)
