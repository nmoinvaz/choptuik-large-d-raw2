import sys
import numpy as np
sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT
import aim_three as T
START = T.series_start('cone/s3_zero14.txt')
R = np.load('refs/refs3_J60.npz')
for J in (60, 80):
    f = AT._flow(J)
    for eps in (0.0, 1e-2):
        F = START(R, f, 3, 1, eps, 1.2)
        for p in (-0.1, -0.3, -0.6, -0.75):
            r = AT.evolve(f, f.load(F, p), AT.CUT)
            print(f"J {J} eps {eps} p {p}: {r['why']} at u {r['end']:.4f}, zeros " + " ".join(f"{z['u']:.4f}(s {np.exp(z['ls']):.3f} peak {z['peak']:.3f})" for z in r['zeros']) + f" top {r['top']:.3f}", flush=True)
