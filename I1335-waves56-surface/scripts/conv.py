import sys, re, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_map as M
sys.argv = argv
np.seterr(all="ignore")
rays = []
for line in open(argv[2]):
    m = re.search(r"x0 \((.*?)\) y0 \((.*?)\) turns \((.*?)\)", line)
    if m:
        rays.append([complex(g) for g in m.groups()])
x, y, t = min(rays, key=lambda r: abs(r[2].imag))
z = np.array([x, y])
for terms in (14, 16, 18, 20, 22, 24):
    bg = M.Bg(argv[1], terms=terms)
    r = M.newton(bg, z, 0.0, 200, it=30)
    if r is None:
        print("terms %d no ring" % terms, flush=True)
    else:
        print("terms %d turns %.7f %+.7fi trace %.2f %+.2fi |tr| %.1f det-1 %.0e" % (terms, r["turns"].real, r["turns"].imag, r["trace"].real, r["trace"].imag, abs(r["trace"]), abs(r["det"] - 1)), flush=True)
