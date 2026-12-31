#!/usr/bin/env python3
"""spec.py CHUNK STATE... : the largest Fourier size in each eighth of the harmonics 0 to CHUNK/2, over all chunks of CHUNK
consecutive numbers of a state (the last number, mu, left out)."""
import struct
import sys

import numpy as np


def read(path):
    with open(path) as f:
        rows = f.read().split("\n")
    i = next(k for k, s in enumerate(rows) if s.startswith("n "))
    return [sum(struct.unpack(">d", bytes.fromhex(x))[0] for x in s.split()) for s in rows[i + 1:] if s]


m = int(sys.argv[1])
for path in sys.argv[2:]:
    v = read(path)
    c = np.array(v[:-1]).reshape(-1, m)
    even = np.abs(np.fft.rfft(c, axis=1)) / m
    odd = np.abs(np.fft.rfft(np.hstack([c, -c]), axis=1))[:, 1::2] / (2 * m)  # the antiperiodic extension
    a = np.array([e if e[-m // 8:].max() < o[-m // 8:].max() else o[: len(e)] if len(o) >= len(e) else np.append(o, 0) for e, o in zip(even, odd)])
    w = a.shape[1]
    top = [a[:, k * w // 8:(k + 1) * w // 8].max() for k in range(8)]
    print(f"{path.split('out-s5walk/')[-1]:28s} " + " ".join(f"{x:.1e}" for x in top))
