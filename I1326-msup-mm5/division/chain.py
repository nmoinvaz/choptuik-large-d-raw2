#!/usr/bin/env python3
"""Every quad-double value of the first lane where two traces' bits differ, up to a line: chain.py A B LANE LAST"""
import struct
import sys
from fractions import Fraction

f = lambda h: struct.unpack(">d", bytes.fromhex(h))[0]
A, B = ([ln.split() for ln in open(p)] for p in sys.argv[1:3])
lane, last = sys.argv[3], int(sys.argv[4])
val = lambda p: sum(Fraction(f(h)) for h in p)
for i, (a, b) in enumerate(zip(A[:last], B[:last])):
    if a[0] == "q" and a[3] == lane:
        x, y = val(a[4:]), val(b[4:])
        r = 0.0 if x == y else float(abs(x - y) / max(abs(x), abs(y)))
        print(f"line {i + 1:4d} k={a[1]} {a[2]:4s} value {float(x): .3e}  relative difference {r:.2e}  parts equal {a[4:] == b[4:]}")
