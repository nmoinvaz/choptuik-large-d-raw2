#!/usr/bin/env python3
"""dtable.py OUT.txt STATE...: for each state D, the period Delta = 2 pi (2 mu + mean of the second field), the rate d of the
fall-off exp(-d k) of the periodic fields' harmonics (line in ln over k 4..14, clean.py's) and the line's largest misfit in ln."""
import math
import sys
from fractions import Fraction
import struct

from clean import read, slope

lines = ["# D  Delta  d  d*Delta  misfit_ln  state"]
for path in sys.argv[2:]:
    head, v = read(path)
    words = dict(s.split(" ", 1) for s in head if " " in s)
    D = float(words["D"].split()[0])
    c = v[:-1].sum(axis=1).reshape(70, -1)
    mean = sum(Fraction(a) + Fraction(b) for a, b in v[c.shape[1] : 2 * c.shape[1]]) / c.shape[1]
    delta = 2 * math.pi * float(2 * (Fraction(v[-1][0]) + Fraction(v[-1][1])) + mean)
    d, miss, _ = slope(c, 4, 14)
    lines.append(f"{D:.4f} {delta:.7f} {d:.3f} {d * delta:.2f} {miss:.2f} {path.split('out-s5walk/')[-1]}")
text = "\n".join(lines) + "\n"
open(sys.argv[1], "w").write(text)
print(text, end="")
