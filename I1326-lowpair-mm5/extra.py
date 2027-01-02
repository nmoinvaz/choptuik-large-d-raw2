"""extra.py ROUND: the known cases 11 and 12, and a second resolution of 15 to 17 at all the state's powers, one after another"""
import os
import subprocess
import sys
import time

OUT = "/Users/nathan/Source/out-lowpair"
PY = OUT + "/venv/bin/python"
CODE = OUT + "/pin2/solver/newmath/low_pair.py"
# solution, state, J, M, pair 1 start, pair 2 start
JOBS = [(15, "up/n15_M57", 145, 41, "0.0258,1.0557", "0.5715,2.087"),
        (16, "up/n16_M49", 153, 41, "0.0209,1.0536", "0.565,2.083"),
        (17, "up/n17_M49", 161, 41, "0.0165,1.0518", "0.560,2.080"),
        (11, "t3/n11_M41", 110, 41, "0.0501,1.0671", "0.604,2.106"),
        (11, "t3/n11_M41", 110, 33, "0.0501,1.0671", "0.604,2.106"),
        (12, "up/n12_M57", 120, 49, "0.0432,1.0636", "0.595,2.100"),
        (12, "up/n12_M57", 120, 33, "0.0432,1.0636", "0.595,2.100")]

for k, state, j, m, start, second in JOBS:
    name = f"n{k}_D_M{m}"
    args = ["nice", "-n", "10", PY, "-B", CODE, "solve", f"{OUT}/states/{state}.txt", f"--solution={k}", f"--J={j}", f"--M={m}", f"--start={start}",
            f"--pair2={second}", f"--cache={OUT}/cache", f"--out={OUT}/{sys.argv[1]}"]
    t = time.time()
    with open(f"{OUT}/log/{sys.argv[1]}/{name}.log", "w") as log:
        code = subprocess.run(args, stdout=log, stderr=subprocess.STDOUT, env=dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")).returncode
    print(f"{time.strftime('%H:%M:%S', time.gmtime())} {name} J{j} exit {code} {time.time() - t:.0f} s", flush=True)
print("extra done", flush=True)
