import sys, time, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_map as M
sys.argv = argv
bg = M.Bg(argv[1], terms=45)
t = time.time()
for x, y in [(0.1848+0.0908j, -0.2331-0.6377j), (0.1848-0.0908j, -0.2331+0.6377j), (0.17+0.03j, -0.25-0.3j), (0.22+0.06j, -0.4-0.4j), (0.2+0.09j, 0.0-0.6j)]:
    r = M.newton(bg, np.array([x, y]), 0.0, 200, it=40)
    print((x, y), "->", None if r is None else (np.round(r["x"], 5), np.round(r["y"], 5), "turns", np.round(r["turns"], 7), "trace", np.round(r["trace"], 3), "miss %.1e" % r["miss"]), "%.0f s" % (time.time() - t), flush=True)
