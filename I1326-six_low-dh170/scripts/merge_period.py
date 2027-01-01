"""merge_period.py : after `flow_period.py table ACC --write` (which writes the rows of that folder only), put the original files
(csv_orig/) back and append the rows the table made that the originals lack"""
import os
W = "/home/nathan/Worktrees/choptuik-large-d/six_low/solver/newmath"
O = "/home/nathan/Source/out-six_low/csv_orig"
for f in ("flow_period.csv", "flow_period_solves.csv", "flow_period_newton.csv"):
    orig = open(os.path.join(O, f)).read().splitlines()
    new = open(os.path.join(W, f)).read().splitlines()[1:]
    add = [l for l in new if l not in set(orig)]
    open(os.path.join(W, f), "w").write("\n".join(orig + add) + "\n")
    print(f, len(orig) - 1, "->", len(orig) - 1 + len(add))
