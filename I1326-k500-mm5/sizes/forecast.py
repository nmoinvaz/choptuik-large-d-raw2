#!/usr/bin/env python3
"""words, M, J, hours and GB for the solutions above 100, from the floor runs ../floor/floor75.log and floor100.log"""
import math
import re
import sys

sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-k500/solver/inner_conv")
import ladder_climb as c

D = 64 * math.log10(2)  # decimals of one word
step = {}  # (n, words) -> floor step, seconds
for n in (75, 100):
    for x in open(f"/Users/nathan/Source/out-k500/floor/floor{n}.log"):
        if m := re.match(r"== n (\d+) words (\d+),\d+ from (\S+)", x):
            key = int(m[1]), int(m[2]), m[3]
        elif m := re.search(r"\|R\| \S+  step (\S+) .*, ([\d.]+) s  A", x):
            step[key] = float(m[1]), float(m[2])
floor = {75: step[75, 6, "s75_6.txt"][0], 100: step[100, 8, "s100_6.txt"][0]}
words = {75: 6, 100: 6}
d = {n: math.log10(floor[n]) + D * words[n] for n in floor}
slope = (d[100] - d[75]) / 25
print(f"noise factor: 10^{d[75]:.1f} at 75, 10^{d[100]:.1f} at 100, {slope:.3f} decades per solution")
for k in sorted(step):
    print(f"  solution {k[0]} at {k[1]} words from {k[2]}: step {step[k][0]:.2e}, {step[k][1]:.0f} s")

t100 = step[100, 8, "s100_6.txt"][1]
bytes_per = 2517104 * 1024 / (874 * 73**2 * 12)  # resident size sampled in the 8-word run at 100
print(f"seconds per step at 100: {step[100, 6, 'n100_M73.txt'][1]:.0f} at 6 words, {t100:.0f} at 8")
print("solution  F,I    M     J  floor_step  s/step  hours_30_steps    GB")
for n, f, i in ((125, 7, 4), (150, 8, 4), (200, 10, 4), (300, 13, 2), (500, 22, 3)):
    M = 8 * math.ceil((8.5 * math.sqrt(n) - 1) / 8) + 1
    a = 0.00222149 * 104 / (n + 4)
    w = math.sqrt(15.4153043**2 + 1.95 * (n - 100))
    J = c.order(a, w) + n - 25
    size = J * M**2
    t = t100 * (size / (874 * 73**2)) ** 1.15 * (f / 8) ** 2
    gb = bytes_per * size * (f + i) / 1e9
    fl = d[100] + slope * (n - 100) - D * f
    note = "" if (f, i) in ((7, 4), (8, 4), (10, 4)) else "  no such size"
    print(f"{n:8} {f:3},{i} {M:4} {J:5}  1e{fl:<+7.0f} {t:7.0f}  {30 * t / 3600:14.0f}  {gb:5.1f}{note}")
print("largest solution whose floor is 1e-22 or less (tol 1e-20), by fraction words:")
for f in (4, 5, 6, 7, 8, 9, 10, 11, 12):
    print(f"  {f:2} words: {100 + math.floor((D * f - 22 - d[100]) / slope)}")
