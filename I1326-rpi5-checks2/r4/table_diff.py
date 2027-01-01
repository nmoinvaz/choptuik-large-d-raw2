"""Rows of data/check_commands.csv that differ from origin/main's: old and new state, and the totals of both."""
import csv, io, subprocess, collections
def load(t): return {(r["command"], r["cwd"]): r for r in csv.DictReader(io.StringIO(t))}
a = load(subprocess.run(["git", "show", "origin/main:data/check_commands.csv"], capture_output=True, text=True, check=True).stdout)
b = load(open("data/check_commands.csv").read())
st = lambda r: r["status"] or "left out: " + r["left_out"]
moves = collections.Counter((st(a[k]), st(b[k])) for k in a.keys() & b.keys() if st(a[k]) != st(b[k]))
print("rows", len(a), "->", len(b), "gone", len(a.keys() - b.keys()), "new", len(b.keys() - a.keys()))
for (x, y), n in sorted(moves.items(), key=lambda kv: -kv[1]): print(f"{n:4d}  {x}  ->  {y}")
bad = lambda s: s in ("fail", "control silent")
print("now failing, was not:")
for k in sorted(b):
    if bad(st(b[k])) and (k not in a or not bad(st(a[k]))):
        print("  ", k[1], "$", k[0][:150], "|", st(a[k]) if k in a else "new row")
for name, d in (("main", a), ("branch", b)):
    print(name, dict(collections.Counter(st(r).split(":")[0] for r in d.values()).most_common()))
