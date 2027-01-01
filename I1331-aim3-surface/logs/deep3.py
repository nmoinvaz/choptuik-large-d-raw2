import sys
import numpy as np
sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT
import aim_three as T
START = T.series_start('cone/s3_zero14.txt')
R = np.load('refs/refs3_J60.npz')
f = AT._flow(60)
EPS = float(sys.argv[1]); F = (1 - 0.6) * START(R, f, 3, 1, EPS, float(sys.argv[2]))
ls = u = 0.0
n = 0
next_u = 0.0
while u < 1.9:
    F, ls1, u1, mu = f.step(F, ls, u, f.dt)
    if u >= next_u or mu.max() > 0.5:
        i = mu.argmax()
        x_phi = f.x * np.exp(ls)
        print(f"u {u:.4f} s {np.exp(ls):.4f} largest 2m/r {mu.max():.4f} at x {f.x[i]:.3f} (r {x_phi[i]:.4f}); phi0 {F[0]: .4f} edge-phi {F[-1]: .4f} dphi/dx center {f.cen(F):.3f} largest |x dphi/dx| {np.abs(f.x*(f.D@F)).max():.3f}")
        next_u += 0.2 if u < 1.7 else 0.02
        if mu.max() > 0.52 or not np.isfinite(mu).all() or np.exp(ls) < 0.02:
            break
    ls, u = ls1, u1
    n += 1
