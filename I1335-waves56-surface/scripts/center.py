import sys, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_map as M
import light_rays as lr
import flow_polar as F
sys.argv = argv
np.seterr(all="ignore")
for terms in (18, 30):
    bg = M.Bg(argv[1], terms=terms)
    x, y = np.meshgrid(np.geomspace(1.3 * bg.lo, 0.8 * bg.X, 7), np.linspace(-1.5, 1.0, 7), indexing="ij")
    x, y = x.ravel(), y.ravel()
    got = []
    for s in (0.1, 0.4):
        st = np.stack([x * (1 + 1j * s), y - 1j * s * 2])
        Z, turns, tr, res = F.shoot(lr, bg, st, it=40)
        for b in np.nonzero(res < 1e-8)[0]:
            size = np.abs(Z[:, 0, b])
            key = (round(float(turns[b].real), 4), round(float(abs(turns[b].imag)), 4))
            if size.min() >= bg.lo and size.max() <= bg.X and key not in [g[0] for g in got]:
                got.append((key, tr[b], size.min(), size.max()))
        print("terms %d offset %.2f: %d converged" % (terms, s, (res < 1e-8).sum()), flush=True)
    for (re, im), tr, a, b in sorted(got, key=lambda g: g[0][1])[:8]:
        print("  turns %.4f |Im| %.4f |trace| %.1f |x| %.4f..%.4f" % (re, im, abs(tr), a, b), flush=True)
