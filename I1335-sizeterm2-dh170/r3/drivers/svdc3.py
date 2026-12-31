"""The pieces of c with the k smallest singular directions of the l = 0 matching matrix dropped (pseudo-inverse).
    svdc3.py STATE J WORK GUESS K PROCS"""
import sys
import numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath")
import size_match as sm

state, J, work, guess, k, procs = sys.argv[1], int(sys.argv[2]), sys.argv[3], complex(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
ch = sm.Chain(state, J, 36, guess, work=work, procs=procs)
ch.orders()
ch.round()
ch.second(ls=(2, 4))
solve0 = np.linalg.solve


def solve(M, b):
    if k == 0 or M.ndim != 2 or M.shape[0] != M.shape[1] or M.shape[0] != 8 * J + 6:
        return solve0(M, b)
    U, s, Vh = np.linalg.svd(M)
    n = len(s) - k
    w = U[:, :n].conj().T @ b
    return Vh[:n].conj().T @ (w / (s[:n, None] if w.ndim == 2 else s[:n]))


np.linalg.solve = solve
lam = ch.m.lam
for ab, nu in (((2, 0), 2 * lam), ((1, 1), 2 * lam.real)):
    ch.g.setdefault(ab, {})[0] = sm.sourced0(ch.o, ch.P[0], ab, nu)
    ch.say("l = 0", ab, "k", k)
np.linalg.solve = solve0
ch.third(pieces=True)
