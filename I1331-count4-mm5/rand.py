"""a random start vector for Newton's steps at a given rate on the M 96 state: rand.py OUT RE IM SEED"""
import sys
import numpy as np

out, re, im, seed = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
n = 70 * 96
g = np.random.default_rng(seed)
with open(out, "wb") as f:
    np.array([1, n], "<u8").tofile(f)
    np.concatenate([[re, im], g.uniform(-1, 1, n), g.uniform(-1, 1, n)]).astype("<f8").tofile(f)
