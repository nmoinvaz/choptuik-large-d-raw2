#!/usr/bin/env python3
"""second.py D NODES [M]: record the solve walk/nodesM/D.log as the second setting of D's point"""
import json
import os
import re
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/low5/solver/rt")
import rt_low as R

D, nodes = sys.argv[1], sys.argv[2]
M = int(sys.argv[3]) if len(sys.argv) > 3 else 96
with open(f"walk/nodes{M}/{D}.log") as f: text = f.read()
with open("walk/walk.jsonl") as f: own = [r for r in map(json.loads, f) if (r["solution"], r["D"]) == (5, D) and r["taken"] and not r["tag"]]
if not own or not re.search(r"^SOLVED", text, re.M): raise SystemExit(f"FAIL: D {D}: no second setting")
m, err = R.LAST.search(text), re.search(r"Delta's error by the rows ([0-9.e+-]+)", text)
alone = re.search(r"the equations alone ([0-9.e+-]+) \+- ([0-9.e+-]+)", text)
first = re.search(r"^  start Delta ([0-9.]+)", text, re.M)
rows = max(float(err[1]), abs(float(alone[1])), float(alone[2]))
move = abs(float(re.findall(r"weak step [0-9.e+-]+, Delta [0-9.]+ ([0-9.e+-]+)", text)[-1]))
if not move < 3e-7: raise SystemExit(f"FAIL: D {D}: the last step moves Delta by {move:.1e}")
rec = dict(solution=5, D=D, nodes=nodes, M=M, exit=0, log=f"nodes{M}/{D}.log", tag="nodes", start=first[1], Delta=m[2],
           constraint=float(m[4]), top=float(m[5]), ends=max(float(m[6]), float(m[7])), rows=rows, move=move,
           jacobians=len(re.findall(r"^  jacobian \d+: ", text, re.M)), seconds=0.0, taken=True)
R.note("walk", rec)
print(f"D {D}: second minus first {float(m[2]) - float(own[-1]['Delta']):+.1e}  rows {rows:.0e}  move {move:.0e}")
