#!/usr/bin/env python3
"""residual of predicted starts at a D, by variable, order and taper: probe.py D"""
import os, re, subprocess, sys, math
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/low4/solver/rt")
os.chdir("/Users/nathan/Source/out-low4/probe/p45")
S, D = "/Users/nathan/Source/out-low4/s4walk/M96", float(sys.argv[1])
env = dict(os.environ, RAYON_NUM_THREADS="4", VECLIB_MAXIMUM_THREADS="1")
from rt_low import predict_ln
have = [d for d in (4.7, 4.8, 4.9, 5.0, 5.08, 5.18, 5.28, 5.3, 5.39) if d > D + 0.01]
for by in ("1/D", "eps", "ln"):
    for order, taper in ((3, 0), (4, 0), (5, 32), (6, 32)):
        var = {"1/D": lambda d: 1 / d, "eps": lambda d: math.sqrt(d - 3), "ln": lambda d: math.log(d - 3)}[by]
        near = sorted(have, key=lambda d: abs(var(d) - var(D)))[:order]
        P, out = [f"{S}/{d:g}.rts" for d in sorted(near)], f"{by[0]}{order}_{D}.rts"
        if by == "ln":
            predict_ln([(d, f"{S}/{d:g}.rts") for d in sorted(near)], D, out)
        else:
            subprocess.run(["../../rtl10", "predict", out, *P, f"--to={D}", f"--by={by}", *([f"--taper={taper}"] if taper else [])], env=env, capture_output=True, check=True)
        r = subprocess.run(["nice", "-n", "10", "../../rtl10", "resid", out, "--kc=240", "--ks=240"], env=env, capture_output=True, text=True).stdout
        print(by, order, " | ".join(l.strip() for l in r.splitlines() if re.search(r"max|onstraint|Delta", l))[:230], flush=True)
