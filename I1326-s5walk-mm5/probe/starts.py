"""starts.py D NAME STATE...: predicted starts at D by several rules, and each start's residual and period.
Writes probe/NAME.txt and leaves the starts in probe/NAME/."""
import os
import re
import subprocess
import sys

OUT = "/Users/nathan/Source/out-s5walk"
EXE = OUT + "/bin/rtl10"
ENV = dict(os.environ, RAYON_NUM_THREADS="6", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")


def run(*args):
    p = subprocess.run(["nice", "-n", "10", "gtimeout", "600", EXE, *args], capture_output=True, text=True, env=ENV)
    return p.returncode, p.stdout + p.stderr


D, name, states = float(sys.argv[1]), sys.argv[2], sys.argv[3:]
states.sort(key=lambda p: abs(float(open(p).read(200).split("\n")[1].split()[1]) - D))
os.makedirs(f"{OUT}/probe/{name}", exist_ok=True)
with open(f"{OUT}/probe/{name}.txt", "w") as log:
    for by in ("1/D", "D^-1/2", "D"):
        for order in range(4, len(states) + 1):
            tag = f"{by.replace('/', '').replace('^-12', 'root')}_{order}"
            start = f"{OUT}/probe/{name}/{tag}.rts"
            code, text = run("predict", start, *states[:order], f"--to={D}", f"--by={by}")
            if code:
                print(tag, "predict failed", text[-200:], file=log, flush=True)
                continue
            code, text = run("resid", start, "--kc=256", "--ks=320")
            f = re.search(r"max\|F\| ([\d.e+-]+); Delta ([\d.]+)", text)
            c = re.search(r"constraint ([\d.e+-]+), top quarter of harmonics ([\d.e+-]+)", text)
            print(f"by {by} order {order}: max|F| {f[1] if f else None} Delta {f[2][:14] if f else None} constraint {c[1] if c else None} top {c[2] if c else None}", file=log, flush=True)
