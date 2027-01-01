"""the series' cone out to 1.6 R1 on J 330, J 290 and M 33: how far they agree"""
import sys
import numpy as np
sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT
import aim_three as T
out = {}
for tag, path in (("J330", "cone/s3_zero.txt.series.npz"), ("J290", "cone/s3_M41_J290.txt.series.npz"), ("M33", "cone/s3_M33.series.npz")):
    s = T.Series(path)
    t0 = T.central_zero(s, 2 * np.pi / s.f.w)
    r, phi, R1, x1, c1 = T.cone_of(s, 1200, xe=1.4, tau0=t0)
    out[tag] = (r, phi, R1)
    print(tag, "R1", R1, "lapse range v", s.f.v[-1], "reached r/R1", r[-1] / R1, flush=True)
a = out["J330"]
y = np.linspace(0, 1.4, 701)
H = AT.OS.at(np.array([a[0], a[1]]), a[1], a[2] * y)
for tag in ("J290", "M33"):
    b = out[tag]
    d = np.abs(AT.OS.at(np.array([b[0], b[1]]), b[1], b[2] * y) - H)
    print(tag, "against J330, largest difference to", " ".join(f"{m}: {d[y <= m].max():.1e}" for m in (1.0, 1.1, 1.2, 1.3, 1.4)))
