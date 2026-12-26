"""select.py BOX RE OUT: records of box BOX (b1|b2) and line RE chosen for norms: the 3 with the largest columns, the 2 with the largest X, and 4 spread along the line (distinct)"""
import json, glob, os, sys
box, re_, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
R = [json.loads(l) for f in sorted(glob.glob(os.path.expanduser(f"~/inmb3/lines/{box}/*.jsonl"))) for l in open(f)]
R = sorted([v for v in R if v["re"] == re_], key=lambda v: v["l"][1])
col = lambda v: max(v["near"], v["high"], v["wide"])
pick = {}
for v in sorted(R, key=col)[-3:]: pick[v["l"][1]] = v
for v in sorted(R, key=lambda v: v["X"])[-2:]: pick[v["l"][1]] = v
for i in (0, len(R) // 4, len(R) // 2, 3 * len(R) // 4, len(R) - 1):
    pick.setdefault(R[i]["l"][1], R[i])
sel = sorted(pick.values(), key=lambda v: v["l"][1])
open(out, "w").write("".join(json.dumps(v) + "\n" for v in sel))
print(box, re_, len(R), "records;", len(sel), "chosen; im:", [round(v["l"][1], 4) for v in sel], "col:", [round(col(v), 4) for v in sel], "X: %.2e" % max(v["X"] for v in sel))
