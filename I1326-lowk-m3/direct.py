#!/usr/bin/env python3
"""direct.py IN FOLDER L: one held solve with 6 fraction and 4 integer words from the input file IN, written to
FOLDER as low_k.py solve writes it.  The output of the solver streams to FOLDER/direct.log."""
import os, subprocess, sys

sys.path.insert(0, os.path.expanduser("~/Worktrees/choptuik-large-d/lowk/solver/inner_conv"))
import numpy as np
import ladder_climb as lc

src, folder, l = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(folder, exist_ok=True)
exe = os.path.expanduser("~/Worktrees/choptuik-large-d/lowk/solver/inner_conv/ladder/target/release/ladder")
with open(f"{folder}/direct.log", "w") as log:
    rc = subprocess.run(["nice", "-n", "10", exe, src, f"{folder}/out", "0", "1", "1", "30", "1e-14"], stdout=log,
                        stderr=subprocess.STDOUT, env={**os.environ, "LADDER_NUM": "fixed", "LADDER_WORDS": "6,4"}).returncode
if rc:
    sys.exit(f"ladder exit {rc}")
g = [complex(*map(float, x.split()[1:])) for x in open(f"{folder}/direct.log") if x.startswith("g ")][-1]
M, J, a = open(f"{folder}/out").readline().split()[:3]
w = float(open(f"{folder}/out").read(200).split("\n")[1])
Y = lc.read(f"{folder}/out")[4]
rows = np.vstack([Y, np.r_[g, np.zeros(Y.shape[1] - 1)]])
name = f"{folder}/held_w{w:.2f}_l{l}_J{J}_M{M}"
np.savez_compressed(name, Y=rows, a=float(a), w=w)
os.replace(f"{folder}/out", name + ".txt")
print("written", name, flush=True)
