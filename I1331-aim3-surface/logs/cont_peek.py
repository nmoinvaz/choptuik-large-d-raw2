"""solution 3 itself (p = 0, eps = 0) from different margins and grids: zeros, distance to solution 3, where 2m/r is largest"""
import sys
import numpy as np
sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT
for J in (60, 80):
    R = np.load(f'refs/refs3_J{J}.npz')
    f = AT._flow(J)
    for margin in (1.02, 1.2, 1.4, 1.6):
        F = AT.start(R, f, 3, 1, 0.0, margin)
        mu = f.rhs(F)[2]
        r = AT.evolve(f, F, AT.CUT, sample=1)
        rec = np.array(r['record'])
        d = [AT.aligned(R, 3, (z['S'], np.exp(z['ls']), z['gap']))[0] for z in r['zeros']]
        print(f"J {J} margin {margin}: largest |phi| {np.abs(F).max():.3f}, 2m/r at start {mu.max():.4f} at x {f.x[mu.argmax()]:.3f}; {r['why']} at u {r['end']:.5f}, top {r['top']:.3f}, "
              f"zeros at u " + " ".join(f"{z['u']:.5f}" for z in r['zeros']) + " d3 " + " ".join(f"{v:.2e}" for v in d), flush=True)
