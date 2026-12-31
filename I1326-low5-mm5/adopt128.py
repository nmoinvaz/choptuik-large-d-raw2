#!/usr/bin/env python3
"""adopt128.py D DIR START: the solve DIR/D.log from START, by rtc2.sh on 128 points, as the walk's point on 128 points in walk/fine128"""
import os
import re
import shutil
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/low5/solver/rt")
import rt_low as R

D, d, start = sys.argv[1:]
with open(f"{d}/{D}.log") as f: text = f.read()
m, err = R.LAST.search(text), re.search(r"Delta's error by the rows ([0-9.e+-]+)", text)
alone = re.search(r"the equations alone ([0-9.e+-]+) \+- ([0-9.e+-]+)", text)
first = re.search(r"^  start Delta ([0-9.]+)", text, re.M)
ends = max(float(m[6]), float(m[7]))
if not ends < 1e-16: raise SystemExit(f"FAIL: D {D}: the end series' last term is {ends:.1e}")
cmd = f"./rtl10 newton {start} {d}/{D}.rts --kc=256 --ks=320 --weak=288 --fast=1 --iter=8 --noise=1e-19,1e-26 --tau_c=1e-9 --pass=1e-4 --tol=1e-4 --accept=1e-7 --full=1 --curve=1e-14"
os.makedirs("walk/fine128", exist_ok=True)
shutil.copy(f"{d}/{D}.rts", f"walk/fine128/{D}.rts")
with open(f"walk/fine128/{D}.log", "w") as f: f.write(cmd + "\n" + text)
nodes = next(s for s in open(f"{d}/{D}.rts").read().splitlines() if s.startswith("nodes "))[6:].split()
rec = dict(solution=5, D=D, nodes=",".join(f"{float(x):g}" for x in nodes), M=128, exit=0, log=f"fine128/{D}.log", tag="", start=first[1], Delta=m[2],
           constraint=float(m[4]), top=float(m[5]), ends=ends, rows=max(float(err[1]), abs(float(alone[1])), float(alone[2])),
           jacobians=len(re.findall(r"^  jacobian", text, re.M)), taken=True, seconds=0.0)
rec["miss"] = float(rec["Delta"]) - float(rec["start"])
R.note("walk", rec)
print(f"D {D} M 128: {rec['Delta'][:16]}  constraint {rec['constraint']:.0e}  top {rec['top']:.0e}  rows {rec['rows']:.0e}")
