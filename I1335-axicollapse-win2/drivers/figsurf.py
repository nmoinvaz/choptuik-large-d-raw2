import sys
import numpy as np
sys.path.insert(0, '.')
from axi_surface import lines_of, surface
F = 'D:/choptuik-axicollapse-out/ref/figs_new/figs2/'
ticks = {'psi2': None, 'f2': (103.352, 0.05 / 38.95)}
for field in ('psi2', 'f2'):
    lines = lines_of(F + field + 'minmax.pdf')
    curves = [p for p in lines if len(p) > 100]
    short = [p for p in lines if len(p) == 2]
    yt = sorted({round(float(p[0, 1]), 3) for p in short if abs(p[0, 1] - p[1, 1]) < 1e-6})
    xt = sorted({round(float(p[0, 0]), 3) for p in short if abs(p[0, 0] - p[1, 0]) < 1e-6})
    print(field, 'y ticks', yt, 'x ticks', xt)
