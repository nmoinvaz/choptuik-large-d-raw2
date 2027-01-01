#!/usr/bin/env python3
"""shift.py A OUT BY: the state A with its period moved by BY through mu alone (the last unknown); the fields are A's."""
import struct
import sys

import numpy as np

sys.path.insert(0, "/Users/nathan/Source/out-s5walk")
from clean import read
from mix import period

head, v = read(sys.argv[1])
before = period(v)
s = v[-1, 0] + float(sys.argv[3]) / (4 * np.pi)
v[-1] = s, (v[-1, 0] - s) + float(sys.argv[3]) / (4 * np.pi) + v[-1, 1]
assert abs(period(v) - before - float(sys.argv[3])) < 1e-9, "the period missed"
with open(sys.argv[2], "w") as f:
    f.write("\n".join(head) + "\n")
    for x, y in v:
        f.write(f"{struct.pack('>d', x).hex()} {struct.pack('>d', y).hex()}\n")
print(f"shift: period {before:.9f} -> {period(v):.9f}")
