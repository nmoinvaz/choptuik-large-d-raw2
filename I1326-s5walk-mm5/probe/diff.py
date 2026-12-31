#!/usr/bin/env python3
"""diff.py A.rts B.rts: the largest difference of the two states' numbers, and how it is spread over tenths of the vector."""
import struct
import sys


def read(path):
    with open(path) as f:
        rows = f.read().split("\n")
    i = next(k for k, s in enumerate(rows) if s.startswith("n "))
    out = []
    for s in rows[i + 1:]:
        if s:
            hi, lo = (struct.unpack(">d", bytes.fromhex(x))[0] for x in s.split())
            out.append((hi, lo))
    return out


a, b = read(sys.argv[1]), read(sys.argv[2])
assert len(a) == len(b), (len(a), len(b))
d = [(x[0] - y[0]) + (x[1] - y[1]) for x, y in zip(a, b)]
size = max(abs(x[0]) for x in a)
print(f"n {len(d)} size {size:.3g} max|a-b| {max(map(abs, d)):.3g}")
step = len(d) // 9
print("by ninth: " + " ".join(f"{max(map(abs, d[k:k + step])):.1e}" for k in range(0, step * 9, step)))
