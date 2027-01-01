"""The 37 rows that failed on the old multidouble, as rerun (run/results.jsonl), and the other rows of the same run.
Writes tally37.tsv."""
import json, os, collections
H = os.path.dirname(os.path.abspath(__file__))
res = {}
for l in open(f"{H}/run/results.jsonl"):
    r = json.loads(l); res[(r["command"], r["cwd"])] = r
want = [tuple(l.split("\t", 1))[::-1] for l in open(f"{H}/rows37.tsv").read().split("\n") if l]
out, c = ["of37\tstatus\texit\tseconds\tcwd\tcommand\tlast_line"], collections.Counter()
new = [k for k in [(r["command"], r["cwd"]) for r in map(json.loads, open(f"{H}/run/results.jsonl"))][536:]]
for k in new:
    r = res[k]; in37 = k in want
    c[(in37, r["status"])] += 1
    out.append("\t".join(map(str, [int(in37), r["status"], r["exit"], r["seconds"], k[1], k[0], str(r.get("last_line", ""))[:200]])))
open(f"{H}/tally37.tsv", "w").write("\n".join(out) + "\n")
print(len(want), len(new), dict(c))
print("of the 37, not run:", [k for k in want if k not in res])
