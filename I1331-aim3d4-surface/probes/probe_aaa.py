"""probe_aaa.py: a rational continuation of each slice's phi past the cone, against the series and against itself."""
import os
import sys

import numpy as np
from scipy.interpolate import AAA

sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/wip-i1331-aim3d4/solver/matter')
import aim_tune_d4 as D4  # noqa: E402

for sol in (3, 2):
    j = D4.before_zero('in', sol, 5)
    s = D4.Stored('in/' + D4.FILES[sol], j)

    def cont(top, X):
        t = np.linspace(0, top, 400)
        return AAA(t, s.phi(t), rtol=1e-12)(X).real
    X = np.array([1.3, 1.4, 1.45])
    print(f'sol {sol} slice {j}: continued from 1.2 minus series at 1.3, 1.4, 1.45: ' + ' '.join(f'{v:.1e}' for v in cont(1.2, X) - s.phi(X)))
    X = np.array([1.6, 1.8, 2.0, 2.5, 3.0])
    a, b, c = cont(1.4, X), cont(1.3, X), s.phi(X)
    print('   at 1.6 1.8 2 2.5 3: phi ' + ' '.join(f'{v:.4f}' for v in a))
    print('   from 1.4 minus from 1.3 ' + ' '.join(f'{v:.1e}' for v in a - b))
    print('   series minus from 1.4   ' + ' '.join(f'{v:.1e}' for v in c - a))
