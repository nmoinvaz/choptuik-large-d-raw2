"""solution 4: both solves, each of two runs (solve4f_* from start4_M256.txt, solve4g_* from the state the first saved)"""
import csv, re
P = next(float(r["period"]) for r in csv.DictReader(l for l in open("/Users/nathan/Worktrees/choptuik-large-d/readme/paper/family/anc/solution_harmonics.csv") if not l.startswith("#")) if r["solution"] == "4")
print("side newton_steps wall_s verdict period period_minus_file last_residual")
for s in ("up", "dn"):
    a, b = (open(f"solve4{x}_{s}.log").read() for x in "fg")
    last = re.search(r"^(SOLVED|NOT SOLVED) D 4 period (\S+) \S+ (\d+) s", b, re.M)
    steps = len(re.findall(r"^  it ", a + b, re.M)); wall = int(re.search(r" (\d+) s$", a.strip()).group(1)) + int(last.group(3))
    res = re.findall(r"same matrix: residual (\S+)", b)[-1]
    print(s, steps, wall, last.group(1).replace(" ", "_"), last.group(2), f"{float(last.group(2)) - P:+.1e}", res)
for r in csv.DictReader(open("/Users/nathan/Worktrees/choptuik-large-d/readme/solver/newmath/flow_period_solves.csv")):
    if r["solution"] == "4" and float(r["D"]) == 4:
        ours = re.search(r"^SOLVED D 4 period (\S+)", open("solve4g_up.log").read(), re.M).group(1)
        print("stored", r["start"], r["period"], f"ours_up_minus_stored {float(__import__('decimal').Decimal(ours) - __import__('decimal').Decimal(r['period'])):+.1e}")
