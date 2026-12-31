import sys
import numpy as np
sys.path.insert(0, 'D:/choptuik-axicollapse/solver/matter')
from axi_surface import lines_of, surface
F = 'D:/choptuik-axicollapse-out/ref/figs_new/figs2/'
for field in ('psi2', 'f2'):
    curves = [((p[:, 0] - 76.949) / 19.0875, (103.352 - p[:, 1]) * 0.05 / 38.95)
              for p in lines_of(F + field + 'minmax.pdf') if len(p) > 100]
    lo, hi = sorted(curves[8:10], key=lambda a: a[1].mean())
    th = surface(F + 'eps075_' + field + '.pdf')
    print(field, 'eps2 = 0.75:   tau   figure min  surface min | figure max  surface max')
    for t in (-1.0, -0.5, -0.05, 0.5, 1.08, 1.77, 2.62, 3.37, 3.97, 4.94):
        tau, xi, z = min(th, key=lambda a: abs(a[0] - t))
        a, b = (np.interp(tau, c[0][np.argsort(c[0])], c[1][np.argsort(c[0])]) for c in (lo, hi))
        print(f'    {tau:6.2f}  {a:+.4f}  {z.min():+.4f}  | {b:+.4f}  {z.max():+.4f}')
