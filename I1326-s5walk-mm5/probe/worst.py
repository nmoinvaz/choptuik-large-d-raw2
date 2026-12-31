#!/usr/bin/env python3
"""worst.py BEFORE AFTER: the chunk that changed most, with its sizes before and after at k 8, 12, ..., 48."""
import sys

import numpy as np

sys.argv, paths = [sys.argv[0]], sys.argv[1:]
sys.path.insert(0, "/Users/nathan/Source/out-s5walk")
from clean import ODD, read, spectrum
a, b = (read(p)[1][:-1].sum(axis=1).reshape(70, -1) for p in paths)
ch = np.abs(a - b).max(axis=1)
for i in np.argsort(ch)[::-1][:4]:
    print(f"chunk {i} odd {ODD[i]} change {ch[i]:.1e} size {np.abs(a[i]).max():.1e}")
    for c in (a, b):
        s, k = spectrum(c[i], ODD[i])
        print("  " + " ".join(f"{k[j]:g}:{abs(s[j]) / c.shape[1]:.0e}" for j in range(4, min(50, len(s)), 2)))
