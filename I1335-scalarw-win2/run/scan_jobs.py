"""runs the scan, five at a time, one (set, D, l) each into r3/; a part that exists is skipped"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
ROOT, OUT = "D:/choptuik-scalarw", "D:/choptuik-scalarw-out/r4"
BG = "D:/choptuik-scalarw-out/in/bg400,D:/choptuik-vectorw-out/in/bg,D:/choptuik-scalarw-out/in/bg"
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
os.makedirs(OUT, exist_ok=True)
# the cases that decide where growth starts come first; D 3.4 last (slow, and nothing changes sign there)
MID = [4.0, 3.8, 3.7, 3.65, 3.6]
jobs = [("m1", 6.0, 3), ("m1", 5.0, 3)]
jobs += [(s, D, 2) for s in ("m1", "m2") for D in MID]
for l in (3, 4):
    jobs += [(s, D, l) for s in ("m1", "m2") for D in MID + [3.55]]
jobs += [("m1", D, l) for l in (6, 8) for D in (3.8, 3.7, 3.6, 3.55, 3.5, 4.0, 3.65)]
jobs += [(s, D, 2) for D in (3.55, 3.5) for s in ("m1", "m2")]
jobs += [("m2", D, l) for l in (6, 8) for D in (3.6, 3.55, 3.5)]
jobs += [("m1", 3.5, l) for l in (3, 4)] + [("m1", 3.4, 2)]
jobs += [("m1", 5.0, l) for l in (2, 4)]


# not run, for time: the second harmonic count at l = 8, and l = 6, 8 at D 4 and 3.65 (decaying there at every l <= 4)
skipped = [("m2", 3.5, 6), ("m2", 3.6, 6)] + [("m2", D, 8) for D in (3.6, 3.55, 3.5)] + [("m1", D, l) for l in (6, 8) for D in (4.0, 3.65)]
jobs = [j for j in jobs if j not in skipped]


def run(job):
    s, D, l = job
    name = f"{s}_l{l}_D{D:g}"
    part = f"{OUT}/{name}.csv"
    if os.path.exists(part) or os.path.exists(f"{OUT}/stop"):
        return
    need = {3.65: ["D:/choptuik-scalarw-out/in/bg"]}
    t = time.time()
    with open(f"{OUT}/{name}.log", "w") as log:
        rc = subprocess.call(["nice", "-n", "10", sys.executable, f"{ROOT}/solver/newmath/scalar_waves.py", "scan", BG, f"--set={s}", f"--Ds={D:g}", f"--ls={l}", f"--csv={part}"], stdout=log, stderr=log, env=env)
    print(f"{time.strftime('%H:%M', time.gmtime())} {name} exit {rc} in {time.time() - t:.0f} s", flush=True)


with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 5) as ex:
    list(ex.map(run, jobs))
print("queue done", flush=True)
