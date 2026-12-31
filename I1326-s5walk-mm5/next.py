#!/usr/bin/env python3
"""next.py D POOL OUT.rts [--top=6e-5] [--orders=lo:hi]: the start at D from the states in POOL, by 1/D through the lo to hi
nearest (4 to 8), the number with the smallest residual. Writes OUT.rts and prints each one's residual. Exit 3 if the best is above
--top."""
import glob
import os
import re
import shutil
import subprocess
import sys

EXE = "/Users/nathan/Source/out-s5walk/bin/rtl10"
ENV = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")


def run(*args):
    p = subprocess.run(["nice", "-n", "10", "gtimeout", "600", EXE, *args], capture_output=True, text=True, env=ENV)
    return p.returncode, p.stdout + p.stderr


args = [a for a in sys.argv[1:] if not a.startswith("--")]
top = next((float(a.split("=")[1]) for a in sys.argv if a.startswith("--top=")), 6e-5)
D, pool, out = args
Ds = lambda p: float(open(p).read(200).split("\n")[1].split()[1])
states = sorted(glob.glob(pool + "/*.rts"), key=lambda p: abs(Ds(p) - float(D)))
found = []
lo, hi = next(([int(x) for x in a.split("=")[1].split(":")] for a in sys.argv if a.startswith("--orders=")), (4, 8))
for order in range(lo, min(len(states), hi) + 1):
    start = f"{out}.{order}"
    if run("predict", start, *states[:order], f"--to={D}", "--by=1/D")[0]:
        continue
    text = run("resid", start, "--kc=256", "--ks=320")[1]
    f, d = re.search(r"max\|F\| ([\d.e+-]+); Delta ([\d.]+)", text), None
    if f:
        found.append((float(f[1]), order, start, f[2]))
        print(f"D {D} order {order}: max|F| {f[1]} Delta {f[2][:14]}", flush=True)
best = min(found)
shutil.copy(best[2], out)
for _, _, path, _ in found:
    os.remove(path)
print(f"D {D}: order {best[1]}, max|F| {best[0]:.1e}, from {' '.join(f'{Ds(p):g}' for p in states[:best[1]])}")
sys.exit(3 if best[0] > top else 0)
