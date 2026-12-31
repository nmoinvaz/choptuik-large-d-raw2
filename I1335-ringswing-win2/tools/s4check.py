"""Solution 4 near its fold: (1) light_rays_higher's own integrator and Newton scan on a local start grid; (2) the two rings followed down in D from the fold.
usage: s4check.py BGDIR"""
import sys

import numpy as np

sys.path.insert(0, "D:/choptuik-ringswing/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import light_rays_higher as H  # noqa: E402
import ring_resonance as R  # noqa: E402

bg = argv[1]
L = H.load_rays()
S = H.rt_state_class(L)
for name in ("s4_3.9", "s4_3.8"):
    b = S(f"{bg}/{name}_nq128.npz")
    for nsteps in (200, 800):
        zz, Phi, ang, nr, rest = L.closed_rays(b, np.linspace(0.1, 0.3, 21), np.linspace(-0.8, 0.1, 19), nsteps, (b.XLO, 1.0))
        found = []
        for j in np.flatnonzero(nr < 1e-9):
            if all(abs(zz[0, j] - o[0]) > 1e-5 or abs(zz[1, j] - o[1]) > 1e-4 for o in found):
                found.append((zz[0, j], zz[1, j], abs(ang[j]) / 2 / np.pi, Phi[0, 0, j] + Phi[1, 1, j]))
        print(f"{name} nsteps {nsteps}: {len(found)} closed rays on a local grid, best other residual {rest:.1e}", flush=True)
        for o in sorted(found):
            print(f"    x {o[0]:.6f} y {o[1]:.6f} turns {o[2]:.4f} trace {o[3]:+.4f}", flush=True)

sol = R.Solution(4, bg)
fold = np.array([0.16975, -0.25422])
prev = [fold + [0.002, -0.006], fold - [0.002, -0.006]]
for D in (3.927, 3.925, 3.92, 3.915, 3.91, 3.905, 3.9, 3.89, 3.88):
    mu, G = sol.at(D)
    fd = R.Field(mu, G)
    for i in range(2):
        q = R.closed_ray(fd, prev[i], tol=1e-11)
        if q is None:
            print(f"D {D:g} ring {i}: none from ({prev[i][0]:.5f}, {prev[i][1]:.5f})", flush=True)
            continue
        prev[i] = np.array([q["x"], q["y"]])
        print(f"D {D:g} ring {i}: x {q['x']:.6f} y {q['y']:.6f} turns {q['turns']:.4f} trace {q['tr']:+.5f} rotation {q['rot']:.4f}", flush=True)
