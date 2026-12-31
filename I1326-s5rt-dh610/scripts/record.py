#!/usr/bin/env python3
"""record.py OUT D LOGB [--loga=LOGA] [--tag=nodes] [--nodes=LIST] [--M=128]: one line of OUT/walk.jsonl from the logs of a solve's two runs.
Same fields as rt_low.py's records, so that `rt_low.py table` reads them.  A solve counts as taken only when it ends SOLVED with the series' ends below 1e-16."""
import json, os, re, sys, time
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/s5low/solver/rt")
import rt_low
args = [a for a in sys.argv[1:] if not a.startswith("--")]
kw = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
out, D, logb = os.path.abspath(args[0]), args[1], args[2]
text = open(f"{out}/{logb}").read()
texta = open(f"{out}/{kw['loga']}").read() if "loga" in kw else text
m = rt_low.LAST.search(text)
err = re.search(r"Delta's error by the rows ([0-9.e+-]+)", text)
alone = re.search(r"the equations alone ([0-9.e+-]+) \+- ([0-9.e+-]+)", text)
steps = re.findall(r"weak step ([0-9.e+-]+)", text)
first = re.search(r"^  start Delta ([0-9.]+)|jacobian 0: .*?Delta ([0-9.]+)", texta, re.M)
base = os.path.join(os.path.dirname(logb), re.sub(r"(\.a)?\.log$", "", os.path.basename(logb)))
secs = 0.0
if os.path.exists(f"{out}/{base}.time"):
    secs = sum(float(x) for x in re.findall(r"(\d+) s", open(f"{out}/{base}.time").read()))
nodes = kw.get("nodes") or re.search(r"nodes \[([^\]]*)\]", text)[1].replace(" ", "") if (kw.get("nodes") or re.search(r"nodes \[([^\]]*)\]", text)) else ""
rec = dict(solution=5, D=D, nodes=nodes, M=int(kw.get("M", 128)), exit=0, log=logb, tag=kw.get("tag", ""), start=(first[1] or first[2]) if first else None,
           seconds=secs, jacobians=len(re.findall(r"^  jacobian", text, re.M)))
taken = False
if m and err:
    ends = max(float(m[6]), float(m[7]))
    rec.update(Delta=m[2], constraint=float(m[4]), top=float(m[5]), ends=ends, move=float(steps[-1]) if steps else None,
               rows=max(float(err[1]), abs(float(alone[1])), float(alone[2])) if alone else float(err[1]))
    rec["miss"] = float(rec["Delta"]) - float(rec["start"]) if rec["start"] else None
    taken = ends < 1e-16 and (rec["miss"] is None or abs(rec["miss"]) < 1e-3 * float(rec["Delta"]))
rec.update(taken=taken, utc=time.strftime("%Y-%m-%d %H:%M", time.gmtime()))
with open(f"{out}/walk.jsonl", "a") as f: f.write(json.dumps(rec) + "\n")
print(f"D {D}: " + (f"Delta {rec['Delta']} rows {rec['rows']:.1e} constraint {rec['constraint']:.1e} top {rec['top']:.1e} ends {rec['ends']:.0e} move {rec['move']} {rec['seconds']:.0f} s" if m and err else "no SOLVED line") + ("" if taken else "  NOT TAKEN"))
sys.exit(0 if taken else 1)
