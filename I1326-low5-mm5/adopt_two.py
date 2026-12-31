#!/usr/bin/env python3
"""adopt_two.py M D: the two-run solve two<M>/D.{a,b}.log as D's point on M points, if it passes; an earlier point at D is refused"""
import json
import os
import re
import shutil
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/low5/solver/rt")
import rt_low as R

M, D = int(sys.argv[1]), sys.argv[2]
with open(f"two{M}/{D}.a.log") as f: a = f.read()
with open(f"two{M}/{D}.b.log") as f: text = f.read()
if not re.search(r"^SOLVED", text, re.M): raise SystemExit(f"FAIL: D {D} M {M}: not SOLVED")
m, err = R.LAST.search(text), re.search(r"Delta's error by the rows ([0-9.e+-]+)", text)
alone = re.search(r"the equations alone ([0-9.e+-]+) \+- ([0-9.e+-]+)", text)
move = abs(float(re.findall(r"weak step [0-9.e+-]+, Delta [0-9.]+ ([0-9.e+-]+)", text)[-1]))
ends = max(float(m[6]), float(m[7]))
rows = max(float(err[1]), abs(float(alone[1])), float(alone[2]))
top, con = float(m[5]), float(m[4])
if not (ends < 1e-16 and rows < 3e-7 and move < 3e-7 and con < 1e-6 and top < 1e-7):
    raise SystemExit(f"FAIL: D {D} M {M}: ends {ends:.1e} rows {rows:.1e} move {move:.1e} constraint {con:.1e} top {top:.1e}")
old = [json.loads(line) for line in open("walk/walk.jsonl")]
for r in old:
    if (r["D"], r["M"], r["tag"]) == (D, M, "") and r["taken"]:
        print(f"D {D}: the point {r['Delta'][:16]} is refused, {float(r['Delta']) - float(m[2]):+.1e} from this one")
        r.update(taken=False, refused=f"{float(r['Delta']) - float(m[2]):+.1e} from a solve with a start from the converted states")
with open("walk/walk.jsonl", "w") as f: f.write("".join(json.dumps(r) + "\n" for r in old))
os.makedirs(f"walk/M{M}", exist_ok=True)
for end in ("rts", "log"):
    if os.path.exists(f"walk/M{M}/{D}.{end}"):
        os.makedirs("walk/void/refused", exist_ok=True)
        os.replace(f"walk/M{M}/{D}.{end}", f"walk/void/refused/M{M}_{D}.{end}")
shutil.copy(f"two{M}/{D}.rts", f"walk/M{M}/{D}.rts")
with open(f"walk/M{M}/{D}.log", "w") as f: f.write(text + a)                  # the table reads the first line's settings
nodes = next(s for s in open(f"two{M}/{D}.rts").read().splitlines() if s.startswith("nodes "))[6:].split()
rec = dict(solution=5, D=D, nodes=",".join(f"{float(x):g}" for x in nodes), M=M, exit=0, log=f"M{M}/{D}.log", tag="",
           start=re.search(r"^  start Delta ([0-9.]+)", a, re.M)[1], Delta=m[2], constraint=con, top=top, ends=ends, rows=rows, move=move,
           jacobians=len(re.findall(r"^  jacobian \d+: ", a + text, re.M)), taken=True,
           seconds=sum(float(v) for v in re.findall(r"^ *([0-9.]+) real", a + text, re.M)))
rec["miss"] = float(rec["Delta"]) - float(rec["start"])
R.note("walk", rec)
print(f"D {D} M {M}: {m[2][:16]}  constraint {con:.0e}  top {top:.0e}  rows {rows:.0e}  move {move:.0e}")
