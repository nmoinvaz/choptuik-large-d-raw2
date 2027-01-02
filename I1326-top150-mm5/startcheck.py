"""predict solved states from lower ones, as ladder_climb.py leap builds its start: the error of omega, A,
the center's harmonics and all fields"""
import sys

import numpy as np

REPO = "/Users/nathan/Worktrees/choptuik-large-d/top150/solver/inner_conv"
UP = "/Users/nathan/Source/out-k500/up"
sys.path.insert(0, REPO)
args, sys.argv = sys.argv, sys.argv[:1]
import ladder_climb as c

S = {m: c.read(f"{UP}/n{m}.txt") for m in (60, 70, 75, 80, 90, 100, 110, 125)}


def start(near, n, M, J, var="sqrt", mapped=True):
    x = lambda m: np.sqrt(m + 1.0) if var == "sqrt" else float(m)
    fit2 = [np.polyfit([x(m) - x(near[-1]) for m in near], [f(S[m]) ** 2 for m in near], len(near) - 1)
            for f in (lambda q: q[3], lambda q: abs(q[4][0, 0]))]
    w, A = (np.sqrt(np.polyval(p, x(n) - x(near[-1]))) for p in fit2)
    t = {m: S[m][3] ** -2 for m in near}
    L = {m: np.prod([(w**-2 - t[j]) / (t[m] - t[j]) for j in near if j != m]) for m in near}
    center = sum(L[m] * c.fit(S[m][4][:1], M, 0)[0] / S[m][3] for m in near) * w
    b = 3.2 * c.quantities(w, center)[2]
    Y, Z = (sum(L[m] * c.fit(c.revar(c.extend(S[m][i], J), S[m][2], 3.2 * c.quantities(S[m][3], S[m][4][0])[2], J), M, J)
                / S[m][3] ** (i - 3) for m in near) * w ** (i - 3) for i in (4, 5))
    return w, A, b, Y, Z


if __name__ == "__main__":
    for n, near in ((110, (60, 70, 80, 90, 100)), (125, (70, 80, 90, 100, 110)), (110, (80, 90, 100)),
                    (125, (90, 100, 110)), (125, (75, 90, 100, 110))):
        _, J, a, w0, Y0, Z0 = S[n]
        M = 105
        w, A, b, Y, Z = start(near, n, M, J)
        T = [c.fit(c.revar(F, a, b, J), M, J) for F in (Y0, Z0)]
        cen = np.abs(Y[0] - T[0][0]).max() / abs(T[0][0, 0])
        per = np.concatenate([np.abs(F - G).max(1) / np.abs(G).max(1) for F, G in ((Y, T[0]), (Z, T[1]))])
        per = per.reshape(2, J + 1)
        w2 = start(near, n, M, J, "k")[:2]
        print(f"{n} from {near}: omega off {w - w0:+.2e}  A off {A - abs(Y0[0, 0]):+.2e}  (in k: {w2[0] - w0:+.2e} "
              f"{w2[1] - abs(Y0[0, 0]):+.2e})  center {cen:.1e}  fields max over j<=100 {per[:, :101].max():.1e}  "
              f"j<=J/2 {per[:, : J // 2].max():.1e}  all {np.nanmax(per):.1e}  median {np.median(per):.1e}", flush=True)
    for near in ((100, 110, 125), (75, 90, 100, 110, 125)):
        for var in ("sqrt", "k"):
            w, A, b = start(near, 150, 105, 1296, var)[:3]
            print(f"150 from {near} in {var}: omega {w:.7f}  A {A:.6f}  Delta {2 * np.pi / w:.7f}  a {b:.10f}")
    p, q = start((100, 110, 125), 150, 105, 1296), start((75, 90, 100, 110, 125), 150, 105, 1296)
    F, G = (c.revar(x[3], x[2], p[2], 1296) for x in (q, p))
    F = c.fit(c.revar(q[3], q[2], p[2], 1296), 105, 1296)
    per = np.abs(F - p[3]).max(1) / np.abs(p[3]).max(1)
    print("150: 5-point against 3-point Y, by j: " + " ".join(f"{j}:{per[j]:.1e}" for j in (0, 100, 300, 600, 900, 1100, 1296)))
