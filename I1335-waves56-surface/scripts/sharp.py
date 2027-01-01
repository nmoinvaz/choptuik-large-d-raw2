import sys, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import flow_polar as F
sys.argv = argv
xs = np.linspace(0, 1, 2001)
for name in argv[1:]:
    S = F.Slices("C:/Users/nathan/Source/out-waves56/tab/%s.npz" % name, 48)
    a, c = S.at(xs)[:2]
    lx = xs[1:]
    d = np.abs(np.diff(a, axis=0)) / np.diff(xs)[:, None]             # da/dx
    i = np.unravel_index(d.argmax(), d.shape)
    dc = np.abs(np.diff(c, axis=0)) / np.diff(xs)[:, None]
    j = np.unravel_index(dc.argmax(), dc.shape)
    print("%s: a %.3f..%.3f, largest |da/dx| %.0f at x %.4f; largest |dc/dx| %.1f at x %.4f; c(0) min %.5f" % (name, a.min(), a.max(), d.max(), xs[i[0]], dc.max(), xs[j[0]], c[0].min()))
