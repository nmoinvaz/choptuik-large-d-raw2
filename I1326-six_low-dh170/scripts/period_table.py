"""period_table.py: markdown rows of the periods of solution 6 (flow_period_solves.csv) with the second grid and the moved starts beside them"""
import csv
from decimal import Decimal
W = "/home/nathan/Worktrees/choptuik-large-d/six_low/solver/newmath/"
acc = {(r["solution"], r["D"]) for r in csv.DictReader(open(W + "flow_period.csv"))}
rows = [r for r in csv.DictReader(open(W + "flow_period_solves.csv")) if r["solution"] == "6" and float(r["D"]) <= 4]
by = {}
for r in rows:
    by.setdefault(r["D"], {})[r["start"]] = Decimal(r["period"])
print("| D | Δ, first grid | second grid − first | moved starts − first (up, down) | accepted |\n|---|---|---|---|---|")
for D in sorted(by, key=float, reverse=True):
    g = by[D]
    if "G1" not in g:
        continue
    f = lambda k: f"{float(g[k] - g['G1']):+.1e}" if k in g else "not run"
    mv = f"{f('G1_hup')}, {f('G1_hdn')}" if "G1_hup" in g else "not run"
    print(f"| {D} | {g['G1']:.12f} | {f('G2')} | {mv} | {'yes' if ('6', D) in acc else 'no'} |")
