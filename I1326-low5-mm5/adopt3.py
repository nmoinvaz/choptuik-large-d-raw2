#!/usr/bin/env python3
"""adopt3.py D: the solve walk/M128/D.log as D's point on 128 points, if it passes"""
import os
import re
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/low5/solver/rt")
import rt_low as R

D = sys.argv[1]
with open(f"walk/M128/{D}.log") as f: text = f.read()
if not re.search(r"^SOLVED", text, re.M): raise SystemExit(f"FAIL: D {D}: not SOLVED")
m, err = R.LAST.search(text), re.search(r"Delta's error by the rows ([0-9.e+-]+)", text)
alone = re.search(r"the equations alone ([0-9.e+-]+) \+- ([0-9.e+-]+)", text)
first = re.search(r"^  start Delta ([0-9.]+)", text, re.M)
move = abs(float(re.findall(r"weak step [0-9.e+-]+, Delta [0-9.]+ ([0-9.e+-]+)", text)[-1]))
ends = max(float(m[6]), float(m[7]))
rows = max(float(err[1]), abs(float(alone[1])), float(alone[2]))
top, con = float(m[5]), float(m[4])
if not (ends < 1e-16 and rows < 3e-7 and move < 3e-7 and con < 1e-6 and top < 1e-7):
    raise SystemExit(f"FAIL: D {D}: ends {ends:.1e} rows {rows:.1e} move {move:.1e} constraint {con:.1e} top {top:.1e}")
os.replace(f"walk/M128/{D}.out.rts", f"walk/M128/{D}.rts")
nodes = next(s for s in open(f"walk/M128/{D}.rts").read().splitlines() if s.startswith("nodes "))[6:].split()
rec = dict(solution=5, D=D, nodes=",".join(f"{float(x):g}" for x in nodes), M=128, exit=0, log=f"M128/{D}.log", tag="", start=first[1], Delta=m[2],
           constraint=con, top=top, ends=ends, rows=rows, move=move, jacobians=len(re.findall(r"^  jacobian \d+: ", text, re.M)), taken=True, seconds=0.0)
rec["miss"] = float(rec["Delta"]) - float(rec["start"])
R.note("walk", rec)
print(f"D {D} M 128: {rec['Delta'][:16]}  constraint {con:.0e}  top {top:.0e}  rows {rows:.0e}  move {move:.0e}")
