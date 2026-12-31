"""Does the near-null cluster of the l = 0 matrix at nu = 0 hold a second, constraint-violating solution?  For the last K right
singular vectors of the l = 0 (1, 1) matrix, the residual of the rows tt, tr, rr alone (the first order mode left out), and the
unit combination with the smallest residual of those rows.
    nullmix.py STATE J WORK GUESS [ku] [tol] [K]"""
import sys, copy
import numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath")
import size_match as sm

state, J, work, guess = sys.argv[1], int(sys.argv[2]), sys.argv[3], complex(sys.argv[4])
ku = int(sys.argv[5]) if len(sys.argv) > 5 else 36
tol = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-10
K = int(sys.argv[7]) if len(sys.argv) > 7 else 4
ch = sm.Chain(state, J, ku, guess, work=work, procs=1, tol=tol)
ch.orders()
ch.round()
ch.second((0,))
o, p0, m = ch.o, ch.P[0], ch.m
s = ch.g[(1, 1)][0]
xs = (0.2, 0.4, 0.55, 0.84)
s0 = sm.sourced0(o, p0, (1, 1), 0.0, fixed={})
U, sv, Vh = np.linalg.svd(s0.M)
print("last singular values", sv[-K - 1:], flush=True)
homog = lambda path: [(x, Y, T) for x, Y, T, _ in path]
res, ys_ = [], []
for k in range(K):
    w = Vh[-1 - k].conj()
    yc, _ = sm.unwind(homog(s0.pc), w[:s0.nc])
    ys, _ = sm.unwind(homog(s0.ps), -w[s0.nc:])
    nodes = {**ys, **yc}
    yw = np.array([nodes[x] for x in s.xs])
    fake = copy.copy(s).bind(p0)
    fake.y, fake.bn, fake.nu = yw, np.zeros_like(s.bn), 0.0
    r = sm.check_order2(o, {(1, 1): {0: fake}}, xs, rho=0.005, which=((1, 1),), by_row=True, lin_only=True, raw=True)
    keys = sorted(k_ for k_ in r if k_[3] in ("tt", "tr", "rr"))
    res.append(np.concatenate([r[k_] for k_ in keys]))
    ys_.append(yw)
    print("vector %d (from the end): |residual| %.3e |y| %.3e" % (k, np.linalg.norm(res[-1]), np.linalg.norm(yw)), flush=True)
R = np.array(res).T
Uu, sr, Vr = np.linalg.svd(R)
print("singular values of the residual map on the cluster", sr, flush=True)
c = Vr[-1].conj()
print("best combination (coefficients on the singular vectors from the end):", np.round(c, 4), "|residual| %.3e" % sr[-1], flush=True)
yb = sum(ci * y for ci, y in zip(c, ys_))
tg = np.array([(np.fft.fft(sm.st.background_dict(p0.bg, float(x))[2]["ph_10"]) / p0.bg.Nt)[p0.mO % p0.bg.Nt] for x in s.xs])
sl = slice(p0.off[2], p0.off[3])
for tag, y in (("last singular vector", ys_[0]), ("best combination", yb)):
    yw_ = y[:, sl]
    sc = np.vdot(yw_, tg) / np.vdot(yw_, yw_)
    print("%-22s chi block against d phi0 / d tau: misfit %.3e (all x)" % (tag, np.linalg.norm(sc * yw_ - tg) / np.linalg.norm(tg)), flush=True)
