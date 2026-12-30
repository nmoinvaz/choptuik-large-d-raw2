"""every planted truth and control on the final code, five at a time: one log per command in r5/, and exits.txt with each command, its exit code, the expected one and its last line"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
ROOT, OUT = "D:/choptuik-scalarw", "D:/choptuik-scalarw-out/r7"
B, E = "D:/choptuik-vectorw-out/in/bg", "D:/choptuik-scalarw-out/in/bg"
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
src = open(f"{ROOT}/solver/newmath/scalar_waves.py", encoding="utf-8").read()
ns = {}; exec(src[src.index("SETS = {"):src.index("def bg_path")], ns)
def find(name):
    for d in (f"{E}400", B, E):
        if os.path.exists(f"{d}/{name}.npz"): return f"{d}/{name}.npz"
    raise SystemExit("no sample " + name)
D4, D5, D6 = (find(ns["SETS"]["m1"][D]) for D in (4.0, 5.0, 6.0))
# every sample of the two sets except the one that fails the check, which has its own line
used = sorted({find(n) for m in ns["SETS"].values() for n in m.values() if n != ns["SETS"]["m1"][3.65] and not n.startswith("d39")})
# (name, expected exit, arguments of scalar_waves.py)
jobs = [("eqs", 0, ["eqs"]), ("eqs_chat", 1, ["eqs", "--mutate=chat"]), ("eqs_coupling", 1, ["eqs", "--mutate=coupling"]), ("eqs_nodamp", 1, ["eqs", "--mutate=nodamp"]),
        ("bg", 0, ["bg", *used]), ("bg_D3.65_M96", 1, ["bg", find(ns["SETS"]["m1"][3.65])]), ("bg_norm", 1, ["bg", D4, "--mutate=norm"]),
        ("mms", 0, ["mms"]), ("mms_chat", 1, ["mms", "--mutate=chat"]),
        ("flat", 0, ["flat", "--dxi=0.02"]), ("flat_chat", 1, ["flat", "--dxi=0.02", "--n=2", "--mutate=chat"]), ("flat_angular", 1, ["flat", "--dxi=0.02", "--n=2", "--mutate=angular"]),
        ("flat_nodamp", 1, ["flat", "--dxi=0.02", "--n=2", "--mutate=nodamp"]),
        ("plant", 0, ["plant", D4, "2"]), ("plant_eps0", 1, ["plant", D4, "2", "--eps=0"]), ("plant_chat", 1, ["plant", "--mutate=chat"]),
        ("gauge", 0, ["gauge", D5, f"--csv={OUT}/scalar_waves_gauge.csv"]), ("gauge_wrong", 0, ["gauge", D5, "--mutate=gauge", f"--csv={OUT}/scalar_waves_gauge_control.csv"]),
        ("l1", 0, ["rates", D5, "1", "--checks=0", f"--csv={OUT}/scalar_waves_l1.csv"]),
        ("rates_D6", 0, ["rates", D6, "2", f"--csv={OUT}/planted_D6.csv"]), ("rates_D5", 0, ["rates", D5, "2", f"--csv={OUT}/planted_D5.csv"]), ("rates_D4", 0, ["rates", D4, "2", f"--csv={OUT}/planted_D4.csv"]),
        ("rates_D6_ends", 0, ["rates", D6, "2", "--checks=0", "--refine=0", "--mutate=ends", "--iters=20", f"--csv={OUT}/scalar_waves_control.csv"])]
jobs += [("bg_walk_D3.9_3.95", 0, ["bg", find("d39c_D3.9000_M96_nq400"), find("d39c_D3.9500_M96_nq400")]), ("bg_walk_D3.85_M96", 1, ["bg", find("d39c_D3.8500_M96_nq400")])]
for M in (48, 64):
    jobs += [(f"bg_walk_M{M}", 1, ["bg", *[find(f"d39b_D{D}00_M{M}_nq400") for D in ("3.85", "3.90", "3.95")]])]
only = sys.argv[1:]
if only:
    jobs = [j for j in jobs if j[0] in only]


def run(job):
    name, want, args = job
    t = time.time()
    with open(f"{OUT}/{name}.log", "w") as log:
        rc = subprocess.call(["nice", "-n", "10", sys.executable, f"{ROOT}/solver/newmath/scalar_waves.py", *args], stdout=log, stderr=log, env=env, cwd=f"{ROOT}/solver/newmath")
    last = open(f"{OUT}/{name}.log").read().strip().splitlines()[-1:]
    line = f"{name} exit {rc} (expected {want}) {time.time() - t:.0f} s | scalar_waves.py {' '.join(a.replace(B + '/', 'BG/').replace(E + '400/', 'BG/').replace(E + '/', 'BG/').replace(OUT + '/', '') for a in args)} | {(last or [''])[0][:220]}"
    print(line, flush=True)
    with open(f"{OUT}/exits.txt", "a") as h:
        h.write(line + "\n")


with ThreadPoolExecutor(int(os.environ.get("WORKERS", "5"))) as ex:
    list(ex.map(run, jobs))
print("finals done", flush=True)
