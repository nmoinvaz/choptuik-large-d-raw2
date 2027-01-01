"""what collapses at weak strength: the start of mode m at eps, and its run"""
import sys
import numpy as np
sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT
import aim_three as T
START = T.series_start('cone/s3_zero14.txt')
R = np.load('refs/refs3_J60.npz')
f = AT._flow(60)
g = AT._flow(int(R['J']))
for m in (1, 2):
    v = R['v3'][m - 1]
    F = START(R, f, 3, m, 1e-2, 1.2)
    F0 = START(R, f, 3, m, 0.0, 1.2)
    d = F - F0
    print(f"mode {m}: ref vector largest {np.abs(v).max():.3f}; added field largest {np.abs(d).max():.4f} at x {f.x[np.abs(d).argmax()]:.3f}; "
          f"x dF/dx largest: state {np.abs(f.x * (f.D @ F0)).max():.3f}, added {np.abs(f.x * (f.D @ d)).max():.3f}; 2m/r at start {f.rhs(F)[2].max():.3f}")
    for p in (0.0, -0.6, -0.9):
        r = AT.evolve(f, f.load(F, p), AT.CUT, sample=1)
        rec = np.array(r['record'])
        print(f"  p {p}: {r['why']} at u {r['end']:.4f}, zeros at " + " ".join(f"{z['u']:.4f}" for z in r['zeros']) + f", peak {r['top']:.3f}; 2m/r first past 0.15 at u "
              f"{rec[rec[:, 3] > 0.15][0, 0] if (rec[:, 3] > 0.15).any() else np.nan:.4f}")
