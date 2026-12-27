"""mergerows.py -- rows of my new points (new.txt: SOL D FILE per line) merged into the table by (solution, D)"""
import csv, json, subprocess, sys, tempfile, os
W = "/home/nathan/Worktrees/choptuik-large-d/wip-i1326-walk2"; T = f"{W}/hp/data/points_log_s6_s11.csv"; PY = "/home/nathan/Source/venv-1326s5/bin/python"
new = [l.split() for l in open("/home/nathan/Source/out-1326walk2/new.txt") if l.strip()]
d = tempfile.mkdtemp(dir="/home/nathan/Source/out-1326walk2/run"); files = []
for k, D, f in new:
    p = f"{d}/{k}_{D}.jsonl"
    f = "/home/nathan/Source/out-1326walk2/" + f
    with open(p, "w") as h: h.writelines(l for l in open(f) if json.loads(l)["D"] == D)
    files.append(f"{k}:dh170:{p}")
subprocess.run([PY, f"{W}/solver/inner_conv/log_colloc.py", "rows", f"{d}/mine.csv"] + files, check=True)
old = open(T).read().rstrip("\n").split("\n"); head, old = old[0], old[1:]; mine = open(f"{d}/mine.csv").read().rstrip("\n").split("\n")[1:]
key = lambda l: (int(l.split(",")[0]), float(l.split(",")[1]))
mk = {key(l) for l in mine}; rows = [l for l in old if key(l) not in mk] + mine
rows.sort(key=lambda l: (key(l)[0], -key(l)[1]))
open(T, "w").write("\n".join([head] + rows) + "\n"); print(len(old), "old rows,", len(mine), "new,", len(rows), "now")
