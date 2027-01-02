#!/usr/bin/env python3
"""solve_table.py: one row per solve of the walk logs: D, grid, Newton iterations, last residual, period, seconds (markdown)"""
import re, glob, sys
rows = []
for f in sorted(glob.glob("logs/s5_*_G[12]_walk.log")):
    m = re.search(r"s5_([0-9.]+)_(G[12])_walk", f)
    t = open(f).read().splitlines()
    its = [l for l in t if re.match(r"\s+it \d+ residual", l)]
    fin = [l for l in t if l.startswith("SOLVED")]
    res = re.findall(r"same matrix: residual (\S+)", "\n".join(t))
    first = re.search(r"it 0 residual (\S+)", "\n".join(t))
    if fin:
        s = fin[0].split()
        rows.append((float(m.group(1)), m.group(2), len(its), first.group(1) if first else "", (res[-1] if res else (re.findall(r"-> (\S+) step", "\n".join(t)) or [""])[-1]), s[4][:12], s[-2]))
print("| D | grid | Newton iterations | residual at iteration 0 | last residual | period | seconds |")
print("|---|---|---|---|---|---|---|")
for r in sorted(rows, reverse=True):
    print("| " + " | ".join(str(x) for x in r) + " |")
