"""run.py ROUND WORKERS KIND...: the jobs of the kinds (A, B, C) through the pinned low_pair.py, WORKERS at a time, hardest first, one log each"""
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

OUT = "/Users/nathan/Source/out-lowpair"
PY = OUT + "/venv/bin/python"
CODE = OUT + "/pin2/solver/newmath/low_pair.py"
# solution: (pair 1 start, pair 2 start)
START = {13: ("0.0374,1.0607", "0.586,2.096"), 14: ("0.0311,1.0580", "0.578,2.091"), 15: ("0.0258,1.0557", "0.5715,2.087"),
         16: ("0.0209,1.0536", "0.565,2.083"), 17: ("0.0165,1.0518", "0.560,2.080"), 18: ("0.0124,1.0502", "0.555,2.077"),
         19: ("0.0087,1.0488", "0.551,2.074"), 20: ("0.0052,1.0475", "0.547,2.071"), 21: ("0.0018,1.0462", "0.543,2.069"),
         22: ("-0.0015,1.0452", "0.539,2.067"), 23: ("-0.0050,1.0442", "0.535,2.065"), 24: ("-0.0084,1.0435", "0.531,2.063"),
         25: ("-0.01165,1.0428", "0.528,2.061"), 26: ("-0.0145,1.0420", "0.525,2.059"), 27: ("-0.0172,1.0411", "0.522,2.058"),
         28: ("-0.0198,1.0403", "0.519,2.056"), 29: ("-0.0222,1.0396", "0.516,2.055"), 30: ("-0.0245,1.0390", "0.513,2.053")}
J = {13: 128, 14: 137, 15: 145, 16: 153, 17: 161, 18: 169, 19: 177, 20: 185, 21: 194, 22: 202, 23: 210, 24: 218, 25: 226, 26: 233, 27: 241, 28: 249,
     29: 257, 30: 265}
JUP = {13: (148, 41), 14: (157, 41), 18: (189, 33), 19: (197, 33), 20: (205, 41), 21: (214, 41), 22: (222, 41), 23: (230, 41), 24: (238, 41),
       25: (246, 41), 26: (253, 41), 27: (261, 41), 28: (269, 41), 29: (277, 41), 30: (285, 41)}


def jobs(kind):
    for k in sorted(START, reverse=True):
        fine = f"up/n{k}_M{49 if k in (16, 17) else 57}.txt"
        if kind == "A":
            yield k, fine, J[k], 49, True, "A"
        elif kind == "B" and k in JUP:
            yield k, f"up/n{k}_Jup.txt", JUP[k][0], JUP[k][1], False, "B"
        elif kind == "B":                                            # no second state at enough harmonics: the same one cut at 16 powers less
            yield k, fine, J[k] - 16, 41, False, "B"
        elif kind == "C" and k in (15, 20, 25, 30):
            yield k, fine, J[k], 57, False, "C"


def run(job):
    k, state, j, m, second, kind = job
    name = f"n{k}_{kind}"
    args = ["nice", "-n", "10", PY, "-B", CODE, "solve", f"{OUT}/states/{state}", f"--solution={k}", f"--J={j}", f"--M={m}", f"--start={START[k][0]}",
            f"--cache={OUT}/cache", f"--out={OUT}/{ROUND}"] + ([f"--pair2={START[k][1]}"] if second else [])
    t = time.time()
    with open(f"{OUT}/log/{ROUND}/{name}.log", "w") as log:
        code = subprocess.run(args, stdout=log, stderr=subprocess.STDOUT, env=dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")).returncode
    print(f"{time.strftime('%H:%M:%S', time.gmtime())} {name} J{j} M{m} exit {code} {time.time() - t:.0f} s", flush=True)


ROUND = sys.argv[1]
with ThreadPoolExecutor(int(sys.argv[2])) as pool:
    list(pool.map(run, [job for kind in sys.argv[3:] for job in jobs(kind)]))
print("round done", flush=True)
