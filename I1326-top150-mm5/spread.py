"""how far the starts from different sets of solved states differ at 130 and 137: Y at power 0"""
import numpy as np

from planted import start

SETS = ((80, 90, 100, 110, 125), (75, 90, 100, 110, 125), (70, 90, 100, 110, 125), (75, 80, 100, 110, 125),
        (80, 100, 110, 125), (90, 100, 110, 125), (70, 80, 90, 100, 110, 125))
for n in (125, 130, 137):
    sets = SETS if n != 125 else ((70, 80, 90, 100, 110), (75, 80, 90, 100, 110), (60, 70, 90, 100, 110), (80, 90, 100, 110))
    got = [start(n, s) for s in sets]
    for s, (w, y) in zip(sets[1:], got[1:]):
        print(f"{n}  {s} less {sets[0]}: omega {w - got[0][0]:+.1e}  Y {np.abs(y[0] - got[0][1][0]).max():.1e}")
