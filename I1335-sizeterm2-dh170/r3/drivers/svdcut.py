"""The l = 0 order 2 solutions with the k smallest singular directions of the matching matrix dropped (pseudo-inverse), the change
of the solution and the l = 0 order 2 residual.
    svdcut.py STATE J WORK GUESS K [K ...]"""
import sys
import numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath")
import size_match as sm

state, J, work, guess = sys.argv[1], int(sys.argv[2]), sys.argv[3], complex(sys.argv[4])
ks = [int(v) for v in sys.argv[5:]]
ch = sm.Chain(state, J, 36, guess, work=work, procs=1)
ch.orders()
ch.round()
solve0 = np.linalg.solve
drop = [0]


def solve(M, b):
    if M.ndim != 2 or M.shape[0] != M.shape[1] or M.shape[0] != 8 * J + 6 or drop[0] == 0:
        return solve0(M, b)
    U, s, Vh = np.linalg.svd(M)
    n = len(s) - drop[0]
    w = U[:, :n].conj().T @ b
    return Vh[:n].conj().T @ (w / (s[:n, None] if w.ndim == 2 else s[:n]))


np.linalg.solve = solve
base = None
for k in ks:
    drop[0] = k
    g = {}
    for ab, nu in (((2, 0), 2 * ch.m.lam), ((1, 1), 2 * ch.m.lam.real)):
        s = sm.sourced0(ch.o, ch.P[0], ab, nu)
        g[ab] = {0: s}
        y = np.array([s.nodes[x] for x in s.xs]).ravel()
        if k == 0:
            base = base or {}
            base[ab] = y
        print("k %d %s: |u - u_0|/|u_0| %.3e" % (k, ab, np.linalg.norm(y - base[ab]) / np.linalg.norm(base[ab])), flush=True)
    out = sm.check_order2(ch.o, g, (0.2, 0.4, 0.55, 0.84), which=((2, 0), (1, 1)))
    for key, v in out.items():
        if key[2] == 0:
            print("k %d %s residual %.3e source %.3e ratio %.2e" % (k, key, v[0], v[1], v[0] / v[1]), flush=True)
