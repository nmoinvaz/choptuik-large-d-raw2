"""The rows still marked fail, by the class the first run's triage gave them: still_fail.tsv.  Run from the checkout."""
import collections, csv, os
O = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
first = {}
for l in open("~/Source/out-checks/r1/triage.tsv").read().split("\n")[1:]:
    p = l.split("\t")
    if len(p) > 3:
        first[(p[3], p[2])] = p[0]
c, out = collections.Counter(), ["class\tcwd\tcommand\tdecisive line"]
for r in csv.DictReader(open("data/check_commands.csv")):
    if r["status"] != "fail":
        continue
    line = list(r.values())[-1].replace("\t", " ")[:200]
    k = first.get((r["command"], r["cwd"]), "not in the first run's list")
    c[k] += 1
    out.append("\t".join([k, r["cwd"], r["command"], line]))
open(os.path.join(O, "r4/still_fail.tsv"), "w").write("\n".join(out) + "\n")
print(sum(c.values()), "rows fail")
for k, n in c.most_common():
    print(f"{n:4d}  {k}")
