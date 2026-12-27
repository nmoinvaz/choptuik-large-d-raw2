"""The N sweep at D 12 and 11 (M 41, uend 1.3) as one table, from logs/sweep_*.log and hp/data/solutions_all_D.csv.

A run is converged when its last step is below 1e-10 and the residual before it below 1e-20.  The nearest solution is the
one whose period at this D is closest to the run's last period.  Exit 0 if no converged run is within 1e-3 of solution 6,
1 if one is.  --mutate=period takes D 11's solution 6 to have the period 4.19153 and must exit 1.

usage: sweep_table.py SOLUTIONS_CSV [--mutate=period]
"""
import csv
import json
import math
import re
import sys

periods = {}
with open(sys.argv[1]) as f:
    for r in csv.DictReader(f):
        if r["D"] in ("11", "12"):
            periods.setdefault(r["D"], {})[int(r["solution"])] = float(r["Delta"])
with open("cone.jsonl") as f:
    cone = {c["D"]: c for c in map(json.loads, f) if c["solution"] == 6}
for D in ("11", "12"):
    periods[D][6] = cone[D]["period_from_state"]
if "--mutate=period" in sys.argv:
    periods["11"][6] = 4.19153

reached = False
print("| D | N | log10 N^p (solution 6) | first step | last residual | last step | converged | last period | nearest solution | off it by |")
print("|---|---|---|---|---|---|---|---|---|---|")
for D in ("12", "11"):
    for N in (48, 56, 64, 88):
        with open(f"logs/sweep_D{D}_M41_N{N}_u1.3.log") as f:
            steps = re.findall(r"eq Y (\S+) eq Z (\S+) cone (\S+); step (\S+) damping \S+ Delta after (\S+)", f.read())
        residual = max(map(float, steps[-1][:3]))
        step, period = float(steps[-1][3]), float(steps[-1][4])
        converged = step < 1e-10 and residual < 1e-20
        near = min(periods[D], key=lambda s: abs(periods[D][s] - period))
        off = period / periods[D][near] - 1
        reached = reached or (converged and abs(period / periods[D][6] - 1) < 1e-3)
        print(f"| {D} | {N} | {cone[D]['p'] * math.log10(N):.1f} | {float(steps[0][3]):.1f} | {residual:.0e} | {step:.0e} "
              f"| {'yes' if converged else 'no'} | {period:.7f} | {near if converged else '-'} "
              f"| {f'{off:+.1e}' if converged else '-'} |")
sys.exit(1 if reached else 0)
