# the polar x of the rays' xi on every slice: xring.py STATE...
import sys
import numpy as np
args = sys.argv[1:]; sys.argv = sys.argv[:1]
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves4/solver/newmath")
import waves_higher as W
for p in args:
    sl = W.Slices(p, 64)
    out = []
    for xi in (0.14, 0.17, 0.2, 0.24, 0.28):
        x = sl.direct(xi)[0]
        out.append("xi %.2f: x %.4f..%.4f" % (xi, x.min(), x.max()))
    print(p, "; ".join(out), flush=True)
