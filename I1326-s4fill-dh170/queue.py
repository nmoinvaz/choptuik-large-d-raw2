#!/usr/bin/env python3
"""queue.py OUT SOL D,D,... [--busy=D,D,..] [--slots=4] [--maxF=1.5e-6] [--first=CORE]

Runs drive.py --auto=1 for each D in the list, at most --slots at a time, one core a slot.  --busy names the D of drive.py jobs that already run,
one to a slot.  A D whose best start has max|F| above --maxF is put back (drive.py exits 3) until a solve ends and the pool has changed.
Writes OUT/logs/queue_<SOL>.log.
"""
import os, subprocess, sys, threading, time
out, sol, ds = sys.argv[1:4]
opt = dict(a[2:].split("=", 1) for a in sys.argv[4:] if a.startswith("--") and "=" in a)
todo = [d for d in ds.split(",") if d]
busy = [d for d in opt.get("busy", "").split(",") if d]
slots = int(opt.get("slots", 4)); maxF = opt.get("maxF", "1.5e-6"); first = int(opt.get("first", 0))
PY = "/home/nathan/Source/venv-1326s5/bin/python"
lock = threading.Lock(); changed = threading.Condition(lock); gen = [0]
log = open(f"{out}/logs/queue_{sol}.log", "a")
def say(m):
    print(time.strftime("%H:%M:%S", time.gmtime()), m, file=log, flush=True)
def worker(i):
    if i < len(busy):
        subprocess.run(["wait-arriba", "proc", "--full", f"drive.py {out} {sol} {busy[i]} "], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        with changed: gen[0] += 1; changed.notify_all()
        say(f"slot {i}: D {busy[i]} ended")
    deferred = set()
    while True:
        with changed:
            while True:
                pick = next((d for d in todo if d not in deferred), None)
                if pick is not None: todo.remove(pick); break
                if not todo: return
                seen = gen[0]
                changed.wait_for(lambda: gen[0] != seen, timeout=3600); deferred.clear()
        say(f"slot {i}: D {pick} starts")
        env = {**os.environ, "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1"}
        r = subprocess.run(["nice", "-n", "10", PY, f"{out}/drive.py", out, sol, pick, f"--core={first + i}", "--auto=1", f"--maxF={maxF}"],
                           stdout=open(f"{out}/logs/p{sol}_{pick}.out", "w"), stderr=subprocess.STDOUT, env=env).returncode
        with changed:
            if r == 3:
                deferred.add(pick); todo.insert(0, pick); say(f"slot {i}: D {pick} deferred")
            else:
                gen[0] += 1; changed.notify_all()
        say(f"slot {i}: D {pick} exit {r}")
ts = [threading.Thread(target=worker, args=(i,)) for i in range(slots)]
[t.start() for t in ts]; [t.join() for t in ts]
