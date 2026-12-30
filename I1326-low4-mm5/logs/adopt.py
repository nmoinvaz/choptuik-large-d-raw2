#!/usr/bin/env python3
"""adopt.py D=NAME[=START]...: the solve s/NAME.log at D, from START, as a point of the walk in s4walk/M96, with the command at the top of its log"""
import os
import re
import shutil
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
import rt_low as R

os.makedirs("s4walk/M96", exist_ok=True)
for arg in sys.argv[1:]:
    D, name, *start = arg.split("=")
    with open(f"s/{name}.log") as f: text = f.read()
    m, err = R.LAST.search(text), re.search(r"Delta's error by the rows ([0-9.e+-]+)", text)
    alone = re.search(r"the equations alone ([0-9.e+-]+) \+- ([0-9.e+-]+)", text)
    first = re.search(r"^  start Delta ([0-9.]+)|jacobian 0: .*?Delta ([0-9.]+)", text, re.M)
    ends = max(float(m[6]), float(m[7]))
    if not ends < 1e-16: raise SystemExit(f"FAIL: {name}: the end series' last term is {ends:.1e}")
    start = start[0] if start else f"s/start_{D}.rts"
    cmd = f"./rtl10 newton {start} s/{name}.rts --kc=192 --ks=320 --weak=224 --fast=1 --iter=10 --noise=1e-12,1e-19,1e-26 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --accept=1e-7"
    shutil.copy(f"s/{name}.rts", f"s4walk/M96/{D}.rts")
    with open(f"s4walk/M96/{D}.log", "w") as f: f.write(cmd + "\n" + text)
    rec = dict(solution=4, D=D, nodes=R.nodes_of({}, 96), M=96, exit=0, log=f"M96/{D}.log", tag="", start=first[1] or first[2], Delta=m[2],
               constraint=float(m[4]), top=float(m[5]), ends=ends, rows=max(0.0, float(err[1]), *([abs(float(alone[1])), float(alone[2])] if alone else [])),
               jacobians=len(re.findall(r"^  jacobian", text, re.M)), taken=True)
    steps = re.findall(r"weak step ([0-9.e+-]+)", text)
    if steps: rec["step"] = float(steps[-1])
    rec["seconds"] = 0.0
    rec["miss"] = float(rec["Delta"]) - float(rec["start"])
    R.note("s4walk", rec)
    print(f"D {D}: {rec['Delta'][:16]}  constraint {rec['constraint']:.0e}  top {rec['top']:.0e}  rows {rec['rows']:.0e}")
