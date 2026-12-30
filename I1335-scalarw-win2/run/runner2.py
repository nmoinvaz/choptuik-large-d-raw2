"""the runs stage2.py no longer starts (r4/stop), into r6/.  Worker i first waits for one of the old queue's processes to exit (its PID on the command line, at most five processes in all), then takes
the next job.  A job is skipped if its part exists or r6/stop does.  runner2.py PID .."""
import os
import subprocess
import sys
import threading
import time

ROOT, OUT = "D:/choptuik-scalarw", "D:/choptuik-scalarw-out/r6"
IN = "D:/choptuik-scalarw-out/in"
BG = f"{IN}/bg400,D:/choptuik-vectorw-out/in/bg,{IN}/bg"
CODE = f"{ROOT}/solver/newmath/scalar_waves.py"
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")


def scan(name, s, D, l, *extra):
    return name, ["scan", BG, f"--set={s}", f"--Ds={D:g}", f"--ls={l}", f"--csv={OUT}/{name}.csv", *extra]


jobs = [scan("m1_l2_D3.85", "m1", 3.85, 2),
        scan("m2_l2_D3.85", "m2", 3.85, 2, "--refine=0"),      # M = 64 breaks the constraints by just over the bar, which no finer grid mends
        scan("m1_l3_D6", "m1", 6.0, 3), scan("m1_l3_D5", "m1", 5.0, 3), scan("m1_l4_D3.7", "m1", 3.7, 4), scan("m1_l2_D3.4", "m1", 3.4, 2)]
jobs += [scan(f"m1_l8_D{D:g}", "m1", D, 8) for D in (3.55, 3.6, 3.7, 3.5)]
jobs += [scan("m1_l4_D4", "m1", 4.0, 4)]
jobs += [(f"m3_l2_D{D}", ["rates", f"{IN}/bg400/d39b_D{D}00_M48_nq400.npz", "2", "--checks=0", "--refine=0", f"--csv={OUT}/m3_l2_D{D}.csv"]) for D in ("3.85", "3.90", "3.95")]
jobs += [scan("m1_l4_D5", "m1", 5.0, 4)]
lock = threading.Lock()


def pick():
    with lock:
        while jobs and not os.path.exists(f"{OUT}/stop"):
            name, args = jobs.pop(0)
            if not os.path.exists(f"{OUT}/{name}.csv"):
                return name, args
    return None


def work(pid):
    subprocess.call(["wait-arriba", "pid", pid], stdout=subprocess.DEVNULL)
    while True:
        job = pick()
        if job is None:
            return
        name, args = job
        t = time.time()
        print(f"{time.strftime('%H:%M', time.gmtime())} {name} start", flush=True)
        with open(f"{OUT}/{name}.log", "w") as log:
            rc = subprocess.call(["nice", "-n", "10", sys.executable, CODE, *args], stdout=log, stderr=log, env=env, cwd=f"{ROOT}/solver/newmath")
        print(f"{time.strftime('%H:%M', time.gmtime())} {name} exit {rc} in {time.time() - t:.0f} s", flush=True)


threads = [threading.Thread(target=work, args=(p,)) for p in sys.argv[1:]]
for th in threads:
    th.start()
for th in threads:
    th.join()
print("runner2 done", flush=True)
