import sys, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_map as M
sys.argv = argv
np.seterr(all="ignore")
bg = M.Bg(argv[1], terms=45)
T = bg.Delta / 2
z = np.array([0.1848290066 + 0.09076073515j, -0.233125696 - 0.6376839235j])
for t0 in (-0.419316308,):
    r = M.newton(bg, z, t0, 200, it=60)
    print(t0, None if r is None else ("x", r["x"], "y", r["y"], "turns", r["turns"], "trace", r["trace"], "det-1 %.1e" % abs(r["det"] - 1)))
