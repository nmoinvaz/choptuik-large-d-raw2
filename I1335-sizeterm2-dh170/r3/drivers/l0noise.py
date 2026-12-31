"""Sensitivity of the l = 0 (1, 1) order 2 solve to noise in its matrix and right side.
    l0noise.py STATE J WORK GUESS ETA [ETA ...]"""
import sys
import numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath")
import size_match as sm

state, J, work, guess = sys.argv[1], int(sys.argv[2]), sys.argv[3], complex(sys.argv[4])
etas = [float(v) for v in sys.argv[5:]]
ch = sm.Chain(state, J, 36, guess, work=work, procs=1)
ch.orders()
ch.round()
delta = 2 * ch.m.lam.real
s = sm.sourced0(ch.o, ch.P[0], (1, 1), delta)
M, rhs = s.M, s.rhs
U, sv, Vh = np.linalg.svd(M)
u = np.linalg.solve(M, rhs)
print("J %d  n %d  delta %.6g  |u| %.4e  |rhs| %.4e  |M| %.4e" % (J, len(rhs), delta, np.linalg.norm(u), np.linalg.norm(rhs), sv[0]))
print("smallest singular values / largest:", " ".join("%.2e" % (v / sv[0]) for v in sv[-6:][::-1]))
coef = U.conj().T @ rhs
print("|U_i^H rhs| for them:            ", " ".join("%.2e" % abs(c) for c in coef[-6:][::-1]))
print("|U_i^H rhs| / sigma_i / |u|:      ", " ".join("%.2e" % (abs(c) / v / np.linalg.norm(u)) for c, v in zip(coef[-6:][::-1], sv[-6:][::-1])))
rng = np.random.default_rng(12345)
for eta in etas:
    dM = eta * np.abs(M) * (rng.standard_normal(M.shape) + 1j * rng.standard_normal(M.shape)) / np.sqrt(2)
    dr = eta * np.abs(rhs) * (rng.standard_normal(rhs.shape) + 1j * rng.standard_normal(rhs.shape)) / np.sqrt(2)
    u2 = np.linalg.solve(M + dM, rhs + dr)
    print("eta %g  |du|/|u| %.3e" % (eta, np.linalg.norm(u2 - u) / np.linalg.norm(u)), flush=True)
