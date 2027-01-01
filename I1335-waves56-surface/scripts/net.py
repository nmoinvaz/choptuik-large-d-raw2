import sys, time, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_map as M
import light_rays as lr
sys.argv = argv
np.seterr(all="ignore")
bg = M.Bg(argv[1], terms=int(argv[2]) if len(argv) > 2 else 45)
t = time.time()
nx, ny = 80, 80
x = np.linspace(bg.lo + 0.01, bg.X - 0.01, nx); y = np.linspace(-8, 8, ny)
Xg, Yg = np.meshgrid(x, y, indexing="ij")
z0 = np.stack([Xg.ravel(), Yg.ravel()])
T = bg.Delta / 2
z, Phi, ang, alive = lr.rk4(bg, 0.0, T, z0, 200, xlim=(bg.lo, bg.X))[:4]
F = z - z0
size = np.where(alive, np.hypot(F[0] / 0.05, F[1] / 0.5), np.inf).reshape(nx, ny)
best = []
for i in range(1, nx - 1):
    for j in range(1, ny - 1):
        v = size[i, j]
        if np.isfinite(v) and v <= size[i - 1:i + 2, j - 1:j + 2].min() and v < 20:
            best.append((v, x[i], y[j]))
best.sort()
print("net %.0f s, alive %d of %d, local minima %d" % (time.time() - t, alive.sum(), alive.size, len(best)))
for v, a, b in best[:12]:
    k = int(round((a - x[0]) / (x[1] - x[0]))) * ny + int(round((b - y[0]) / (y[1] - y[0])))
    print("  |F| %.3f x %.4f y %+.3f trace %.2f turns %.4f" % (v, a, b, Phi[0, 0, k] + Phi[1, 1, k], ang[k] / (2 * np.pi)))
