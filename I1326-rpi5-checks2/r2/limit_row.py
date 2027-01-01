"""Which row of limit_miss_table.csv no longer equals hp/data/solutions_all_D.csv (period_all.py check's test)."""
import csv, math
rd = lambda p: list(csv.DictReader(open(p)))
src = {}
for r in rd("hp/data/solutions_all_D.csv"):
    if r["best"] == "1" and r["grade"] == "solved" and r["D"] not in ("inf", ""):
        src.setdefault(int(r["solution"]), []).append((float(r["D"]), float(r["Delta"])))
for r in rd("solver/inner_conv/data/limit_miss_table.csv"):
    if r["suspect"] == "1" or not r["source"].endswith("solutions_all_D.csv"):
        continue
    d = float(r["D"]); near = min(src.get(int(r["solution"]), [(1e9, 0.0)]), key=lambda p: abs(p[0] / d - 1))
    if not (abs(near[0] / d - 1) < 1e-5 and abs(near[1] / float(r["Delta_solved"]) - 1) <= 1e-9):
        print("solution", r["solution"], "D", r["D"], "table", r["Delta_solved"], "solutions_all_D", near)
