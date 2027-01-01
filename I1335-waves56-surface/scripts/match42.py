import sys, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_map as M
import light_rays as lr
import flow_polar as F
import waves_higher as W
sys.argv = argv
np.seterr(all="ignore")
bg = M.Bg(argv[1], terms=18)
h = 8.762438514
x, y = np.meshgrid(np.linspace(0.07, 0.4, 12), np.linspace(-1.6, 1.6, 11), indexing="ij")
x, y = x.ravel(), y.ravel()
rng = np.random.default_rng(int(argv[2]))
got = []
for k in range(3):
    starts = np.stack([x * (1 + 1j * rng.uniform(-1, 1, x.size)), y + 1j * rng.uniform(-1.2, 1.2, x.size)])
    Z, turns, tr, res = F.shoot(lr, bg, starts)
    for b in np.nonzero(res < 1e-8)[0]:
        size = np.abs(Z[:, 0, b])
        key = (round(float(turns[b].real), 4), round(float(turns[b].imag), 4))
        if size.min() >= bg.lo and size.max() <= bg.X and key not in [g[0] for g in got]:
            got.append((key, turns[b], tr[b]))
    print("round %d: %d rays so far" % (k, len(got)), flush=True)
waves = {8: (0.62719, 0.1671), 12: (0.53573, 0.3442), 16: (0.44137, 0.1302)}
print("h %.4f; waves at step 0.01: %s" % (h, waves))
for key, t, tr in sorted(got, key=lambda g: abs(g[0][1])):
    rows = ["l %d %+.3f %.3f (off %+.3f %+.3f)" % (l, W.ring_rate(4.2, l, h, t.imag, tr), W.ring_frequency(4.2, l, h, t, tr), W.ring_rate(4.2, l, h, t.imag, tr) - re, W.ring_frequency(4.2, l, h, t, tr) - im)
            for l, (re, im) in waves.items()]
    print("turns %.5f %+.5fi |trace| %.1f: %s" % (t.real, t.imag, abs(tr), "; ".join(rows)))
