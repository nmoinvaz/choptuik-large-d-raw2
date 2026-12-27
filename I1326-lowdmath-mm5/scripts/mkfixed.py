"""the table of the solves before and after the Chebyshev tables had 80 digits, from the solves' records"""
import json, os
d = os.path.expanduser("~/Worktrees/choptuik-large-d/lowd-math-scratch/pts/mm5/"); load = lambda *f: [json.loads(l) for n in f for l in open(d + n + ".jsonl")]
old, new = load("x9", "q10", "f11"), load("c9", "c10", "c11"); find = lambda R, D, M, lay: next((float(r["Delta"]) for r in reversed(R) if (r["D"], r["M"], r["degrees"]) == (D, M, lay)), None)
main = {"9 19": 3.825543982196, "9 20": 3.650095546557, "10 21": 3.668837312298, "11 25": 3.279531683471}
print("| solution, D, M | points | 50 digits | 80 digits | 80 digits minus the series |\n|---|---|---|---|---|")
for k, D, M, lay in (("9", "19", 89, "3x40+70"), ("9", "20", 89, "3x44+78"), ("10", "21", 105, "2x50+78"), ("11", "25", 105, "2x50+82")):
    a, b = find(old, D, M, lay), find(new, D, M, lay); print(f"| {k}, {D}, {M} | {lay} | {a:.10f} | {b:.10f} | {b - main[k + ' ' + D]:+.1e} |")
