"""look.py ROUND/NAME ...: the lower end's zeros: time, gap ratio, peak and distance to solutions 1, 2, 3"""
import sys
import numpy as np
sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT
for arg in sys.argv[1:]:
    root, name = arg.split('/')
    R = np.load(f'refs/refs3_J{80 if name.endswith("J80") else 60}.npz')
    e, h = AT.load_end(root, name, 'lo'), AT.load_end(root, name, 'hi')
    print(f'== {name}: p {float(e["p"]):.10g}')
    for i in range(len(e['u'])):
        d = [AT.aligned(R, k, (e['S'][i], e['s'][i], e['gap'][i]))[0] for k in (1, 2, 3)]
        diff = np.abs(e['S'][i] - h['S'][i]).max() if i < len(h['u']) else np.nan
        print(f'  zero {i + 1:2d}: gap ratio {e["gap"][i] / e["gap"][i - 1] if i else np.nan:.4f} peak {e["peak"][i]:.4f} s/gap {e["s"][i] / e["gap"][i]:.3f} d1 {d[0]:.3g} d2 {d[1]:.3g} d3 {d[2]:.3g} lo-hi {diff:.1e}')
