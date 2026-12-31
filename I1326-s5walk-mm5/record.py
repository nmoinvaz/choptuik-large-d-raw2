#!/usr/bin/env python3
"""record.py D DIR NAME [--second] [--mutate=ends|kept]: take the solve DIR/NAME.log (start in DIR/NAME.a.log if there is one) into
walk/, in the form solver/rt/rt_low.py's table reads; --second records it as the point's second setting. Exit 1 if it does not count,
also when the solver kept an earlier stage because a finer one did not converge."""
import json
import os
import re
import shutil
import sys

sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/s5walk/solver/rt")
import rt_low as R

OUT = os.path.dirname(os.path.abspath(__file__)) + "/walk"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
D, d, name = args
second = "--second" in sys.argv
with open(f"{d}/{name}.log") as f: text = f.read()
first = text
if os.path.exists(f"{d}/{name}.a.log"):
    with open(f"{d}/{name}.a.log") as f: first = f.read()
m, err = R.LAST.search(text), re.search(r"Delta's error by the rows ([0-9.e+-]+)", text)
alone = re.search(r"the equations alone ([0-9.e+-]+) \+- ([0-9.e+-]+)", text)
if not m or not err: sys.exit(f"FAIL: D {D}: no SOLVED line in {d}/{name}.log")
if m[1] != D: sys.exit(f"FAIL: the log is at D {m[1]}, not {D}")
if "--mutate=kept" in sys.argv: text = re.sub(r"^SOLVED \(", "SOLVED (stage 1e-15 kept, ", text, flags=re.M)
if re.search(r"^SOLVED \(stage \S+ kept", text, re.M): sys.exit(f"FAIL: D {D}: a finer stage did not converge")
ends = max(float(m[6]), float(m[7]))
if "--mutate=ends" in sys.argv: ends = 1e-15
if not ends < 1e-16: sys.exit(f"FAIL: D {D}: the end series' last term is {ends:.1e}")
M = int(m[3])
kind = f"nodes{M}" if second else f"M{M}"
os.makedirs(f"{OUT}/{kind}", exist_ok=True)
shutil.copy(f"{d}/{name}.rts", f"{OUT}/{kind}/{D}.rts")
with open(f"{OUT}/{kind}/{D}.log", "w") as f: f.write(text)
with open(f"{d}/{name}.rts") as f: nodes = next(s for s in f.read().splitlines() if s.startswith("nodes "))[6:].split()
start = re.search(r"^  start Delta ([0-9.]+)", first, re.M)[1]
rec = dict(solution=5, D=D, nodes=",".join(f"{float(x):g}" for x in nodes), M=M, exit=0, log=f"{kind}/{D}.log", tag="nodes" if second else "",
           start=start, Delta=m[2], constraint=float(m[4]), top=float(m[5]), ends=ends, rows=max(float(err[1]), abs(float(alone[1])), float(alone[2])),
           jacobians=len(re.findall(r"^  jacobian", first + (text if first != text else ""), re.M)), taken=True, seconds=0.0)
rec["miss"] = float(rec["Delta"]) - float(rec["start"])
R.note(OUT, rec)
print(f"D {D} M {M}{' second setting' if second else ''}: {rec['Delta'][:16]}  miss {rec['miss']:+.1e}  constraint {rec['constraint']:.0e}  top {rec['top']:.0e}  rows {rec['rows']:.0e}")
