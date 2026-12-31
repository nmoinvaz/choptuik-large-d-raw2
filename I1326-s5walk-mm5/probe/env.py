#!/usr/bin/env python3
"""env.py STATE...: the periodic fields' envelope at every harmonic 4..40, as -ln(env[k+1]/env[k]), and which field holds it."""
import sys

import numpy as np

sys.path.insert(0, "/Users/nathan/Source/out-s5walk")
from clean import ODD, read, spectrum

for path in sys.argv[1:]:
    v = read(path)[1]
    c = v[:-1].sum(axis=1).reshape(70, -1)
    per = [i for i, odd in enumerate(ODD) if not odd]
    size = np.array([np.abs(spectrum(c[i], 0)[0]) for i in per]) / c.shape[1]
    env = size.max(axis=0)
    print(path.split("out-s5walk/")[-1])
    print(" ".join(f"{k}:{np.log(env[k] / env[k + 1]):.2f}/{per[size[:, k].argmax()]}" for k in range(4, 41)))
