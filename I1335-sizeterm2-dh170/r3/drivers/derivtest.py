"""Order 2 check at one state with the derivative of the sourced solutions taken three ways, and the l = 0 (1, 1) solve with
the shift direction as an explicit unknown.
    derivtest.py STATE J WORK GUESS [ku] [tol]"""
import sys
import numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath")
import size_match as sm

state, J, work, guess = sys.argv[1], int(sys.argv[2]), sys.argv[3], complex(sys.argv[4])
ku = int(sys.argv[5]) if len(sys.argv) > 5 else 36
tol = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-10
ch = sm.Chain(state, J, ku, guess, work=work, procs=1, tol=tol)
ch.orders()
ch.second((2, 4))
ch.round()
ch.second((0,))
xs = (0.2, 0.4, 0.55, 0.84)
for rho, width, exact in ((0.02, 9, False), (0.005, 9, False), (0.0025, 9, False), (0.005, 17, False), (0.005, 9, True)):
    sm.DERIV_WIDTH, sm.DERIV_EXACT = width, exact
    print("== rho", rho, "width", width, "exact", exact, flush=True)
    out = ch.order2(xs=xs, rho=rho)

sm.DERIV_WIDTH, sm.DERIV_EXACT = 9, False
o, p0, m = ch.o, ch.P[0], ch.m
delta = 2 * m.lam.real
s = ch.g[(1, 1)][0]
u = np.linalg.solve(s.M, s.rhs)
f0 = {}
s0 = sm.sourced0(o, p0, (1, 1), 0.0, fixed=f0)
U, sv, Vh = np.linalg.svd(s0.M)
w = Vh[-1].conj()
print("sv(0) last three", sv[-3:] / sv[0], "delta", delta, flush=True)
d = s.M @ w
Mw = d / delta
# u = v + (t / delta) w with w^H v = 0: the shift direction w is an unknown, the rest is solved beside it
n = s.M.shape[0]
B = np.zeros((n + 1, n + 1), complex)
B[:n, :n] = s.M
B[:n, n] = Mw
B[n, :n] = w.conj()
rhs = np.concatenate([s.rhs, [0]])
sol = np.linalg.solve(B, rhs)
v, tt = sol[:n], sol[n]
u2 = v + (tt / delta) * w
print("explicit unknown: |u| %.3e  |u2| %.3e  |u - u2|/|u| %.2e  shift coefficient %.3e" % (
    np.linalg.norm(u), np.linalg.norm(u2), np.linalg.norm(u - u2) / np.linalg.norm(u), abs(tt / delta)), flush=True)
