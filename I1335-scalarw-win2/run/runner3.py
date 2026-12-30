"""the last runs, into r6/ (finals into r7/): l = 8 on a finer grid, the final checks and controls, the decaying cases left.  Each worker first waits (for a PID, or for m3.sh), then takes the next job;
r6/stop3 stops the taking.  runner3.py D34PID D6PID"""
import os
import subprocess
import sys
import threading
import time

ROOT, O = "D:/choptuik-scalarw", "D:/choptuik-scalarw-out"
OUT, IN = f"{O}/r6", f"{O}/in"
BG = f"{IN}/bg400,D:/choptuik-vectorw-out/in/bg,{IN}/bg"
CODE = f"{ROOT}/solver/newmath/scalar_waves.py"
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", WORKERS="1")


def scan(D, l, *extra):
    name = f"m1_l{l}_D{D:g}"
    return name, [CODE, "scan", BG, "--set=m1", f"--Ds={D:g}", f"--ls={l}", f"--csv={OUT}/{name}.csv", *extra]


def finals(name, *names):
    return name, [f"{O}/finals7.py", *names]


FINE = ("--dxi=0.01", "--refine=0")
jobs = [scan(3.5, 8, *FINE), scan(3.55, 8, *FINE),
        finals("finals_quick", "eqs", "eqs_chat", "eqs_coupling", "eqs_nodamp", "bg", "bg_D3.65_M96", "bg_norm", "mms", "mms_chat", "bg_walk_D3.9_3.95", "bg_walk_D3.85_M96", "bg_walk_M48",
               "bg_walk_M64", "flat", "flat_chat", "flat_angular", "flat_nodamp", "plant_chat", "gauge", "gauge_wrong"),
        finals("finals_long", "plant", "plant_eps0", "l1", "rates_D6_ends"),
        scan(4.0, 4), scan(3.6, 8, *FINE), scan(3.7, 8)]
lock = threading.Lock()


def pick():
    with lock:
        while jobs and not os.path.exists(f"{OUT}/stop3"):
            name, args = jobs.pop(0)
            if not os.path.exists(f"{OUT}/{name}.csv"):
                return name, args
    return None


def work(wait):
    if wait:
        subprocess.call(["wait-arriba", *wait], stdout=subprocess.DEVNULL)
    while True:
        job = pick()
        if job is None:
            return
        name, args = job
        t = time.time()
        print(f"{time.strftime('%H:%M', time.gmtime())} {name} start", flush=True)
        with open(f"{OUT}/{name}.log", "w") as log:
            rc = subprocess.call(["nice", "-n", "10", sys.executable, *args], stdout=log, stderr=log, env=env, cwd=f"{ROOT}/solver/newmath")
        print(f"{time.strftime('%H:%M', time.gmtime())} {name} exit {rc} in {time.time() - t:.0f} s", flush=True)


waits = [None, ["pid", sys.argv[1]], ["log", "--existing", "--pattern", "m3_l2_D3.85 exit", f"{OUT}/m3.log"], ["pid", sys.argv[2]]]
threads = [threading.Thread(target=work, args=(w,)) for w in waits]
for th in threads:
    th.start()
for th in threads:
    th.join()
print("runner3 done", flush=True)
