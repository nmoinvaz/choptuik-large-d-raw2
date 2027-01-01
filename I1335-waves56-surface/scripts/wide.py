import sys, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_map as M
import light_rays as lr
import flow_polar as F
sys.argv = argv
np.seterr(all="ignore")
bg = M.Bg(argv[1], terms=18)
x, y = np.meshgrid(np.linspace(0.07, 0.4, 12), np.linspace(-1.6, 1.6, 11), indexing="ij")
x, y = x.ravel(), y.ravel()
rng = np.random.default_rng(1)
starts = np.stack([x * (1 + 1j * rng.uniform(-1, 1, x.size)), y + 1j * rng.uniform(-1.2, 1.2, x.size)])
got = []
for k in range(0, starts.shape[1], 132):
    Z, turns, tr, res = F.shoot(lr, bg, starts[:, k:k + 132])
    for b in np.nonzero(res < 1e-8)[0]:
        size = np.abs(Z[:, 0, b])
        key = (round(float(turns[b].real), 5), round(float(abs(turns[b].imag)), 5))
        if size.min() >= bg.lo and size.max() <= bg.X and key not in [g[0] for g in got]:
            got.append((key, tr[b], size.min(), size.max()))
print("%d starts, %d rays" % (starts.shape[1], len(got)))
for (re, im), tr, a, b in sorted(got, key=lambda g: g[0][1]):
    print("  turns %.5f |Im| %.5f |trace| %.1f |x| %.3f..%.3f" % (re, im, abs(tr), a, b))
