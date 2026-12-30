#!/usr/bin/env python3
"""adopt.py D=DIR...: the solve DIR/D.log from DIR/start_D.rts, by solve.sh, as a point of the walk in walk/M96"""
import os
import shutil
import sys
import re

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/low5/solver/rt")
import rt_low as R

NODES = "0.042,0.165,0.28,0.385,0.49,0.595,0.7,0.81,0.915"
EXTRA = {"r8": "--curve=1e-14 --iter=16 --tol=1e-4"}   # options that differ, given later and so in force
os.makedirs("walk/M96", exist_ok=True)
for arg in sys.argv[1:]:
    D, d = arg.split("=")
    with open(f"{d}/{D}.log") as f: text = f.read()
    m, err = R.LAST.search(text), re.search(r"Delta's error by the rows ([0-9.e+-]+)", text)
    alone = re.search(r"the equations alone ([0-9.e+-]+) \+- ([0-9.e+-]+)", text)
    first = re.search(r"^  start Delta ([0-9.]+)|jacobian 0: .*?Delta ([0-9.]+)", text, re.M)
    ends = max(float(m[6]), float(m[7]))
    if not ends < 1e-16: raise SystemExit(f"FAIL: D {D}: the end series' last term is {ends:.1e}")
    cmd = f"./rtl10 newton {d}/start_{D}.rts {d}/{D}.rts --kc=192 --ks=320 --weak=224 --fast=1 --iter=10 --noise=1e-12,1e-19,1e-26 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --accept=1e-7 --full=1 {EXTRA.get(d, '')}".strip()
    shutil.copy(f"{d}/{D}.rts", f"walk/M96/{D}.rts")
    with open(f"walk/M96/{D}.log", "w") as f: f.write(cmd + "\n" + text)
    rec = dict(solution=5, D=D, nodes=NODES, M=96, exit=0, log=f"M96/{D}.log", tag="", start=first[1] or first[2], Delta=m[2],
               constraint=float(m[4]), top=float(m[5]), ends=ends, rows=max(float(err[1]), abs(float(alone[1])), float(alone[2])),
               jacobians=len(re.findall(r"^  jacobian", text, re.M)), taken=True)
    steps = re.findall(r"weak step ([0-9.e+-]+)", text)
    if steps: rec["step"] = float(steps[-1])
    rec["seconds"] = 0.0
    rec["miss"] = float(rec["Delta"]) - float(rec["start"])
    R.note("walk", rec)
    print(f"D {D}: {rec['Delta'][:16]}  constraint {rec['constraint']:.0e}  top {rec['top']:.0e}  rows {rec['rows']:.0e}")
