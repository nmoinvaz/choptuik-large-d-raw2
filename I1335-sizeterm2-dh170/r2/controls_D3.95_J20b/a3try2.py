import sys, os
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath")
import size_match as sm
import numpy as np
os.chdir("/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/4c86f39c-6852-471e-92e6-9410db7353d8/scratchpad/cli/D3.95_J20")
ST = "/home/nathan/Source/out-sizeterm2/in/states/d39c_D3.9500_M96.npz"
ch = sm.Chain(ST, 20, 36, complex(0.015199, 0.668068), ".", 3, print, 72, 1e-12)
ch.orders(); ch.second((2, 4)); ch.round(); ch.second((0,))
for x in (0.2, 0.55, 0.84):
    for a in (0.01, 0.005, 0.0025):
        for dr in ((), (((2, 0), 0),), (((1, 1), 0),)):
            r1 = sm.amplitude(ch.o, ch.g, x, a, drop=dr)
            r2 = sm.amplitude(ch.o, ch.g, x, a / 2, drop=dr)
            print("x", x, "a", a, "drop", dr, {l: "%.2e ratio %.2f" % (r1[l], r1[l] / r2[l]) for l in r1}, flush=True)
