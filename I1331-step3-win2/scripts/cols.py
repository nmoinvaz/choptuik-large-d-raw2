# per basis function and grid: the passes at 1e-11 and at 1e-6 against those at their own amplitudes (solution 1),
# and the eigenvalue nearest -9.28 and the largest one of each set's matrix
import sys, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_start as ns
R = {"1e-6": "D:/choptuik-large-d-raw2/I1331-control-win2", "1e-11": "D:/choptuik-large-d-raw2/I1331-step3-win2/s1e11",
     "scaled": "D:/choptuik-large-d-raw2/I1331-step3-win2/s1a"}
for cells in (4096, 8192):
    W = {n: ns.basis_images(np, d, cells, project=False)[1] for n, d in R.items()}
    for n in ("1e-6", "1e-11"):
        off = sorted((float(np.linalg.norm(W[n][k] - W["scaled"][k]) / np.linalg.norm(W["scaled"][k])), f"{k[0]}{k[1]}")
                     for k in W[n] if k in W["scaled"])
        print(cells, n, "against scaled: median", f"{off[len(off) // 2][0]:.1e}", "worst", " ".join(f"{a} {v:.1e}" for v, a in off[-4:]))
    g = {n: ns.galerkin(np, d, cells) for n, d in R.items()}
    for w in ("flat", "x6"):
        for N in (8, 9, 10):
            print(cells, w, "N", N, " ".join(
                f"{n}: nearest {min((v for v, _ in g[n][w, N]), key=lambda v: abs(v + 9.28)).real:.3f} largest {max((v for v, _ in g[n][w, N]), key=abs).real:.3f} first {g[n][w, N][0][0].real:.3f}"
                for n in R))
