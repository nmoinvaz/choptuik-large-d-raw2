"""eigenvalues of the map over k half echoes on small smooth bases: physical ones are the same for every basis and k (as lambda^k)"""
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, sys.argv[1])
import aim_tune as AT


def km(args):
    J, C, S, k = args
    r = AT.evolve(AT._flow(J), S, C, stop_at=k, always=True)
    if r["why"] != "zeros":
        raise RuntimeError(r["why"])
    return r["zeros"][-1]["S"]


if __name__ == "__main__":
    J = 80
    f = AT._flow(J)
    R = np.load("in/refs12/refs_J80.npz")
    A3 = np.load("direct_J80.npz")
    with ProcessPoolExecutor(3) as ex:
        for sol, S, C in ((2, R["S2"], float(R["C2"])), (3, A3["S"], float(A3["C"]))):
            for k in (1, 2, 3):
                B, P = AT.basis(f, 36)
                try:
                    out = list(ex.map(km, [(J, C, S + 1e-30j * B[:, i], k) for i in range(36)]))
                except RuntimeError as e:
                    print(sol, k, e)
                    continue
                for m in (8, 12, 16, 20, 24, 30, 36):
                    Bm, Pm = AT.basis(f, m)
                    w = np.linalg.eigvals(Pm @ np.array([o.imag / 1e-30 for o in out[:m]]).T)
                    w = w[np.argsort(-abs(w))][:7]
                    print(f"sol {sol} k {k} modes {m:2d}: |w|^(1/k) " + " ".join(f"{abs(e) ** (1 / k):.4g}{'*' if abs(e.imag) > 1e-9 * abs(e) else ''}" for e in w), flush=True)
