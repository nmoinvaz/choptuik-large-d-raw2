#!/usr/bin/env python3
"""secant.py A B C OUT BY: the state A with its period raised by BY, its fields moved along C - B by the matching part of that
difference (B and C are stored states on one grid at two other D). The header, D included, is A's."""
import struct
import sys

import numpy as np

sys.path.insert(0, "/Users/nathan/Source/out-s5walk")
from clean import read
from mix import period

(head, va), (hb, vb), (hc, vc) = (read(a) for a in sys.argv[1:4])
grid = lambda h: [s for s in h if not s.startswith("D ")]
assert grid(head) == grid(hb) == grid(hc), "not one grid"
by = float(sys.argv[5])
t = by / (period(vc) - period(vb))
change = t * ((vc[:, 0] - vb[:, 0]) + (vc[:, 1] - vb[:, 1]))
hi, lo = va[:, 0], va[:, 1]
s = hi + change
u = s - hi
err = (hi - (s - u)) + (change - u) + lo
top = s + err
v = np.column_stack([top, err - (top - s)])
assert abs(period(v) - period(va) - by) < 1e-9, "the period missed"
with open(sys.argv[4], "w") as f:
    f.write("\n".join(head) + "\n")
    for x, y in v:
        f.write(f"{struct.pack('>d', x).hex()} {struct.pack('>d', y).hex()}\n")
print(f"secant: t {t:.6f}, period {period(va):.10f} -> {period(v):.10f} (B {period(vb):.10f}, C {period(vc):.10f}), largest change {np.abs(change).max():.1e}")
