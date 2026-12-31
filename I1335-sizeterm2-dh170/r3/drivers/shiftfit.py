"""How much of the l = 0 (1, 1) residual lies along the shift direction: the residual of u (full) against the linear residual of
    w at nu = delta, fitted by one complex amplitude a, rows tt, tr, rr.
    shiftfit.py STATE J WORK GUESS [ku] [tol]"""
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
fake.nu = delta
ru = sm.check_order2(o, {(1, 1): {0: s}}, xs, rho=0.005, which=((1, 1),), by_row=True, raw=True)
rw = sm.check_order2(o, {(1, 1): {0: fake}}, xs, rho=0.005, which=((1, 1),), by_row=True, lin_only=True, raw=True)
keys = sorted(k for k in ru if k[3] in ("tt", "tr", "rr"))
vu = np.concatenate([ru[k] for k in keys])
vw = np.concatenate([rw[k] for k in keys])
a = np.vdot(vw, vu) / np.vdot(vw, vw)
print("|r_u| %.4e  |L(delta) w| %.4e  a %s  |r_u - a L w| %.4e  reduction %.2f" % (
    np.linalg.norm(vu), np.linalg.norm(vw), a, np.linalg.norm(vu - a * vw), np.linalg.norm(vu - a * vw) / np.linalg.norm(vu)), flush=True)
for k in keys:
    print("x %.2f row %-3s |r_u| %.3e  |r_u - a L w| %.3e" % (k[0], k[3], np.linalg.norm(ru[k]), np.linalg.norm(ru[k] - a * rw[k])), flush=True)
iu = np.vdot(fake.y, s.y) / np.vdot(fake.y, fake.y)
print("projection of u on w (all nodes): %s ; a / that = %s" % (iu, a / iu), flush=True)
