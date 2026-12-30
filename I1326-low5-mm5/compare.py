#!/usr/bin/env python3
"""compare.py DIR/D.log...: each solve against the stored log-grid period of solution 5 at its D"""
import csv
import re
import sys

W = "/Users/nathan/Worktrees/choptuik-large-d/low5"
with open(f"{W}/hp/data/points_log_s5.csv") as f: stored = {float(r["D"]): float(r["Delta"]) for r in csv.DictReader(f)}
for path in sys.argv[1:]:
    with open(path) as f: text = f.read()
    m = re.search(r"^SOLVED.*? D ([0-9.]+) Delta ([0-9.]+) M (\d+); constraint ([0-9.e+-]+), top quarter of harmonics ([0-9.e+-]+)", text, re.M)
    if not m: print(f"{path}: not solved"); continue
    err = re.search(r"Delta's error by the rows ([0-9.e+-]+)", text)[1]
    D = float(m[1])
    cmp = f"stored {stored[D]:.12f} diff {float(m[2]) - stored[D]:+.1e}" if D in stored else "no stored value"
    print(f"D {m[1]:6} M {m[3]} Delta {float(m[2]):.12f} +- {err} (rows)  {cmp}  constraint {m[4]}  top {m[5]}")
