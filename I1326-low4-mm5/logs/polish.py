#!/usr/bin/env python3
"""one more solve of a state, recorded in walk.jsonl as rt_low.py records its own:
polish.py D FROM DIR M NODES THREADS [walk|nodes]"""
import shutil, sys, os
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/low4/solver/rt")
from rt_low import newton, note, regrid
D, src, name, M, nodes, threads, kind = sys.argv[1:8]
out = "/Users/nathan/Source/out-low4/s4walk"
M = int(M)
d = f"{out}/{name}"
os.makedirs(d, exist_ok=True)
kw = dict(out=out, exe="/Users/nathan/Source/out-low4/rtf.sh", threads=int(threads), iter=os.environ.get("ITER", "10"), noise=os.environ.get("NOISE", "1e-12,1e-19"), tol="1e-8")
if kind == "nodes": kw.update(kc=str(max(140, 5 * M // 2)), ks="280", tau_c="1e-8")
start = f"{d}/start_{D}.rts"
regrid(kw, src, start, M, nodes)
rec = dict(solution=4, D=D, nodes=nodes, **newton(kw, start, f"{d}/{D}.rts", M, tag="nodes" if kind == "nodes" else ""))
note(out, dict(rec, taken="Delta" in rec))
print({k: rec.get(k) for k in ("D", "M", "tag", "Delta", "rows", "constraint", "top", "seconds")}, flush=True)
sys.exit(0 if "Delta" in rec else 1)
