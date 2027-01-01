"""the first two eigenvectors from several bases: residual on the grid, factor over a second half echo, angle to the 20-function one"""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1])
import aim_tune as AT
import basis_peek as B2
if __name__ == "__main__":
    J = 80
    f = AT._flow(J)
    R = np.load("refs/refs3_J80.npz")
    S, C = R["S3"], float(R["C3"])
    D = lambda g, k: B2.km((J, C, S + 1e-30j * g, k)).imag / 1e-30
    ref = {}
    for m in (12, 16, 20, 24, 30):
        Bm, Pm = AT.basis(f, m)
        w, v = np.linalg.eig(AT.jacobian(J, C, S, type("S", (), {"map": staticmethod(map)})(), m))
        o = np.argsort(-abs(w))
        for i in range(2):
            e, u = w[o][i], Bm @ v[:, o[i]]
            if abs(e.imag) > 0:
                print(f"modes {m} mode {i + 1}: complex {e:.4g}")
                continue
            u = u.real / u.real[np.abs(u.real).argmax()]
            ref.setdefault(i, {})[m] = u
            a = D(u, 1)
            b = D(u, 2)
            r1 = np.abs(a - e.real * u).max() / np.abs(e.real * u).max()
            r2 = (b @ u) / (a @ u)
            print(f"modes {m} mode {i + 1}: factor {e.real:.5g}, residual {r1:.1e}, factor of the second half echo {r2:.5g}, "
                  f"|b - r2 a|/|b| {np.abs(b - r2 * a).max() / np.abs(b).max():.1e}", flush=True)
    for i, d in ref.items():
        for m, u in d.items():
            print(f"mode {i + 1}: modes {m} against 20: largest difference {np.abs(u - d[20]).max():.2e}")
