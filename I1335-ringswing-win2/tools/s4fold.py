"""Where the fold of solution 4's last pair goes as the pulsing is turned on: from the averaged background (s = 0) up to s = 1, on the full ray equations.
usage: s4fold.py BGDIR"""
import sys

import numpy as np

sys.path.insert(0, "D:/choptuik-ringswing/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_resonance as R  # noqa: E402

sol = R.Solution(4, argv[1])
D0, ring = R.static_fold(sol, "ham", 3.9)
u = np.array([ring["x"], ring["x"] * ring["p"], D0])
print(f"s 0: D_end {D0:.6f} x {u[0]:.5f} y {u[1]:.5f}", flush=True)
E = R.End(sol, "ham")
path = [(0.0, u)]; s = 0.0; step = 0.05
while s < 1.0:
    nxt = min(1.0, s + step)
    if len(path) > 1:
        (sa, ua), (sb, ub) = path[-2], path[-1]
        guess = ub + (ub - ua) * (nxt - sb) / (sb - sa)
    else:
        guess = path[-1][1]
    r = E.solve(guess, nxt)
    if r is None or np.abs(r[0] - guess).max() > 0.08:
        step /= 2
        if step < 2e-3:
            print(f"the fold is lost above s = {s:.4f} (D {path[-1][1][2]:.5f})", flush=True)
            break
        continue
    s = nxt; path.append((s, r[0]))
    print(f"s {s:.4f}: D_end {r[0][2]:.6f} x {r[0][0]:.5f} y {r[0][1]:.5f}", flush=True)
    step = min(step * 1.5, 0.15)
