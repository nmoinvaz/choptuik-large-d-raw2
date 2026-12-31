#!/usr/bin/env python3
"""fine.py STATE... : for the even fields of a state on 128 times, the largest Fourier size at each harmonic 20, 22, ..., 64."""
import struct
import sys

import numpy as np


def read(path):
    with open(path) as f:
        rows = f.read().split("\n")
    i = next(k for k, s in enumerate(rows) if s.startswith("n "))
    return [sum(struct.unpack(">d", bytes.fromhex(x))[0] for x in s.split()) for s in rows[i + 1:] if s]


odd = [0, 0, 1] + [0, 0, 0, 0, 0, 1, 1] * 9 + [0, 0, 0, 1]
for path in sys.argv[1:]:
    c = np.array(read(path)[:-1]).reshape(-1, 128)
    a = np.abs(np.fft.rfft(c[np.array(odd) == 0], axis=1)).max(axis=0) / 128
    print(path.split("out-s5walk/")[-1])
    print("  " + " ".join(f"{h}:{a[h]:.0e}" for h in range(20, 65, 2)))
