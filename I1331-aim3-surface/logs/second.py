"""second.py DIR/NAME ...: a float64 border's lower end: zeros within 0.1 of solution 3, the closest approach to solution 2 (all
zeros, and after solution 3 is left), the first zero on solution 1"""
import sys
import numpy as np
sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT
R = np.load('refs/refs3_J60.npz')
for arg in sys.argv[1:]:
    root, name = arg.split('/')
    e = AT.load_end(root, name, 'lo')
    d = np.array([[AT.aligned(R, k, (e['S'][i], e['s'][i], e['gap'][i]))[0] for k in (1, 2, 3)] for i in range(len(e['u']))])
    stay = next((i for i, v in enumerate(d[:, 2]) if v > 0.1), len(d))
    on1 = next((i + 1 for i, v in enumerate(d[:, 0]) if v < 0.1), 0)
    if np.isnan(d[:on1 or len(d), 1]).all():
        print(f'{name:18s} p {float(e["p"]):+.6e} zeros {len(d):2d}: no zero whose light cone lies in the domain')
        continue
    k = int(np.nanargmin(d[:on1 or len(d), 1]))
    after = d[stay:on1 or len(d), 1]
    print(f"{name:18s} p {float(e['p']):+.6e} zeros {len(d):2d} near solution 3 {stay}  d2 closest {d[k, 1]:.3f} at zero {k + 1}; after solution 3 "
          f"{np.nanmin(after) if len(after) else np.nan:.3f}; solution 1 from zero {on1}")
