#!/usr/bin/env python3
"""parity.py STATE: for each of the 70 chunks, the largest size above k 40 read as periodic and as antiperiodic, against the list."""
import sys

import numpy as np

sys.argv, path = [sys.argv[0]], sys.argv[1]
exec(open("/Users/nathan/Source/out-s5walk/clean.py").read().replace("\nmain()\n", "\n"))
v = read(path)[1]
c = v[:-1].sum(axis=1).reshape(70, -1)
bad = []
for i, (chunk, odd) in enumerate(zip(c, ODD)):
    tail = [np.abs(spectrum(chunk, p)[0][40:]).max() / c.shape[1] for p in (0, 1)]
    if int(tail[1] < tail[0]) != odd:
        bad.append(i)
    if i < 16 or int(tail[1] < tail[0]) != odd:
        print(i, odd, f"periodic {tail[0]:.0e} anti {tail[1] / 2:.0e} size {np.abs(chunk).max():.1e}")
print("disagree:", bad)
