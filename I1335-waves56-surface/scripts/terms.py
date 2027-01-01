import sys, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_map as M
sys.argv = argv
np.seterr(all="ignore")
z = np.array([0.1848290066 + 0.09076073515j, -0.233125696 - 0.6376839235j]); t0 = float(argv[2])
for terms in (18, 20, 24, 28, 32):
    for name, path, tau in (("flow", argv[1], t0), ("stored", "C:/Users/nathan/Source/out-waves4/ring/w/s4_D4.5_nq200_lo0.06_X0.45.npz", 0.0)):
        bg = M.Bg(path, terms=terms)
        r = M.newton(bg, z, tau, 200, it=40)
        print("terms %d %-6s" % (terms, name), "no ring" if r is None else "turns %.7f %+.7fi trace %.3f %+.3fi det-1 %.0e" % (r["turns"].real, r["turns"].imag, r["trace"].real, r["trace"].imag, abs(r["det"] - 1)), flush=True)
