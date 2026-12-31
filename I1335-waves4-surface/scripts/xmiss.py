# where the sample's x series misses the slices: xmiss.py STATE Nt NQ...
import os, sys, time
import numpy as np
from numpy.polynomial import chebyshev as C
args = sys.argv[1:]; sys.argv = sys.argv[:1]
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves4/solver/newmath")
import waves_higher as W
t = time.time()
sl = W.Slices(args[0], int(args[1]))
print("slices %.0f s" % (time.time() - t), flush=True)
xs = np.sin(np.pi * (np.arange(W.OFF) + 0.5) / (2 * W.OFF)) ** 2 * 0.98 + 0.001
xs[:8] = np.linspace(0.0015, 0.02, 8)
a_d, c_d = sl.at(xs)
for nq in (int(v) for v in args[2:]):
    t = time.time()
    xn = np.sqrt((1 - np.cos(np.pi * np.arange(nq + 1) / nq)) / 2)
    a, c = sl.at(xn)
    V = C.chebvander(np.cos(np.pi * np.arange(nq + 1) / nq), nq)
    Wm = C.chebvander(1 - 2 * xs ** 2, nq)
    ea = np.abs(Wm @ np.linalg.solve(V, a) - a_d).max(1)
    ec = np.abs(Wm @ np.linalg.solve(V, c) - c_d).max(1)
    print("nq %d (%.0f s): a miss %.1e, c miss %.1e" % (nq, time.time() - t, ea.max(), ec.max()))
    print("   x: " + " ".join("%.3f:%.0e/%.0e" % (x, u, v) for x, u, v in list(zip(xs, ea, ec))[::3]), flush=True)
