#!/usr/bin/env python3
"""adopt2.py D DIR: the solve DIR/D.log by rtl10 as a point of the walk in walk/M96; its command is read from DIR/D.cmd"""
import os
import re
import shutil
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/low5/solver/rt")
import rt_low as R

NODES = "0.042,0.165,0.28,0.385,0.49,0.595,0.7,0.81,0.915"
D, d = sys.argv[1], sys.argv[2]
with open(f"{d}/{D}.log") as f: text = f.read()
with open(f"{d}/{D}.cmd") as f: cmd = f.read().strip()
if not re.search(r"^SOLVED", text, re.M): raise SystemExit(f"FAIL: D {D}: not SOLVED")
m, err = R.LAST.search(text), re.search(r"Delta's error by the rows ([0-9.e+-]+)", text)
alone = re.search(r"the equations alone ([0-9.e+-]+) \+- ([0-9.e+-]+)", text)
first = re.search(r"^  start Delta ([0-9.]+)|jacobian 0: .*?Delta ([0-9.]+)", text, re.M)
ends = max(float(m[6]), float(m[7]))
rows = max(float(err[1]), abs(float(alone[1])), float(alone[2]))
move = abs(float(re.findall(r"weak step [0-9.e+-]+, Delta [0-9.]+ ([0-9.e+-]+)", text)[-1]))
if not (ends < 1e-16 and rows < 3e-7 and move < 3e-7 and float(m[4]) < 1e-6):
    raise SystemExit(f"FAIL: D {D}: ends {ends:.1e} rows {rows:.1e} move {move:.1e} constraint {float(m[4]):.1e}")
os.makedirs("walk/M96", exist_ok=True)
shutil.copy(f"{d}/{D}.rts", f"walk/M96/{D}.rts")
with open(f"walk/M96/{D}.log", "w") as f: f.write(cmd + "\n" + text)
rec = dict(solution=5, D=D, nodes=NODES, M=96, exit=0, log=f"M96/{D}.log", tag="", start=first[1] or first[2], Delta=m[2],
           constraint=float(m[4]), top=float(m[5]), ends=ends, rows=rows, move=move, jacobians=len(re.findall(r"^  jacobian \d+: ", text, re.M)), taken=True)
steps = re.findall(r"weak step ([0-9.e+-]+)", text)
if steps: rec["step"] = float(steps[-1])
rec["seconds"] = 0.0
rec["miss"] = float(rec["Delta"]) - float(rec["start"])
R.note("walk", rec)
print(f"D {D}: {rec['Delta'][:16]}  constraint {rec['constraint']:.0e}  top {rec['top']:.0e}  rows {rows:.0e}  move {move:.0e}")
