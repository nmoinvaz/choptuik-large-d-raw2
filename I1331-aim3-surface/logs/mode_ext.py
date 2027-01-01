"""the growing modes of solution 3 outside the cone: polynomial least-squares fits of several degrees to the 20-mode vector"""
import numpy as np
C = np.polynomial.chebyshev
R = np.load('refs/refs3_J80.npz')
import sys
sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT
f = AT._flow(80)
for m in (0, 1):
    v = R['v3'][m]
    for deg in (6, 8, 10, 12, 16, 20):
        c = C.chebfit(2 * f.x - 1, v, deg)
        err = np.abs(C.chebval(2 * f.x - 1, c) - v).max()
        out = " ".join(f"{np.abs(C.chebval(2 * np.linspace(0, m_, 400) - 1, c)).max():.2e}" for m_ in (1.1, 1.2, 1.4))
        print(f"mode {m + 1} degree {deg}: off inside {err:.1e}, largest to 1.1, 1.2, 1.4: {out}")
