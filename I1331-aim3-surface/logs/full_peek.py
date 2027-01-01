"""eigenvalues of the half-echo map's Jacobian on the whole grid (every value but the center's), several J"""
import sys
import time
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, sys.argv[1])
import aim_tune as AT
import aim_three as T


def full(J, C, S, ex, h=1e-30):
    jobs = [(J, C, S + 1j * h * np.eye(J + 1)[:, k]) for k in range(1, J + 1)]
    return np.array([M.imag[1:] / h for M, _ in ex.map(AT.half_map, jobs)]).T


def state(sol, J, widen):
    f = AT._flow(J)
    if sol == 3:
        A = np.load("direct_J80.npz")
        g = AT._flow(80)
        S, C = A["S"], float(A["C"])
    else:
        R = np.load("in/refs12/refs_J80.npz")
        g = AT._flow(80)
        S, C = R["S2"], float(R["C2"])
    # the same state on the domain widen times as wide
    S = AT.OS.bary(g.x, g.bw, widen * f.x) @ S
    return S - S[0], C * widen


if __name__ == "__main__":
    with ProcessPoolExecutor(3) as ex:
        for sol, widen in ((2, 1.0), (3, 1.0), (3, 0.99)):
            for J in (40, 60, 80):
                S, C = state(sol, J, widen)
                t = time.time()
                w = np.linalg.eigvals(full(J, C, S, ex))
                w = w[np.argsort(-abs(w))]
                print(f"solution {sol}, widen {widen}, J {J} [{time.time() - t:.0f} s]:",
                      np.array2string(w[:10], precision=4, max_line_width=300), flush=True)
