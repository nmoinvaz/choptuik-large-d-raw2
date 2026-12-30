"""one worker: takes the next job of scan_jobs.py that nobody has a part, log or claim for, until none is left"""
import os, subprocess, sys, time
exec(open("D:/choptuik-scalarw-out/scan_jobs.py").read().split("with ThreadPoolExecutor")[0])
for job in jobs:
    s, D, l = job
    name = f"{s}_l{l}_D{D:g}"
    if os.path.exists(f"{OUT}/{name}.log") or os.path.exists(f"{OUT}/{name}.csv") or os.path.exists(f"{OUT}/stop"):
        continue
    try:
        open(f"{OUT}/{name}.claim", "x").close()
    except FileExistsError:
        continue
    run(job)
print("worker done", flush=True)
