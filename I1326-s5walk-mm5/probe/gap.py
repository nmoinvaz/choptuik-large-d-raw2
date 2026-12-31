#!/usr/bin/env python3
"""gap.py SVALS.txt [LO HI]: the singular values of a `rtshoot svals` output between LO and HI (1e-6 and 1) with their
index from 0, and the ratio of each to the one below."""
import sys

with open(sys.argv[1]) as f: line = next(s for s in f if s.startswith("svals "))
v = [float(x) for x in line.split(" smallest ")[1].split(" at ")[0].split()]
lo, hi = (float(x) for x in sys.argv[2:4]) if len(sys.argv) > 3 else (1e-6, 1.0)
print(f"{len(v)} values, {sum(x < lo for x in v)} below {lo:g}")
for i, x in enumerate(v):
    if lo <= x < hi:
        print(f"{i:4d}  {x:.3e}  x{x / v[i - 1]:.1f}" if i else f"{i:4d}  {x:.3e}")
