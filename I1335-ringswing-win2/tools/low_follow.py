import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
import ring_resonance as R

import os
BG = os.environ.get('BG', 'D:/choptuik-ringswing-out/bg/low')
for k, D in [(int(a), float(b)) for a, b in (v.split(':') for v in sys.argv[1:])]:
    sol = R.Solution(k, BG)
    mu, G = sol.at(D)
    st = R.center(R.Ham(mu, G, 'mean'))
    z = np.array([st['x'], st['x'] * st['p']]); prev = z.copy(); s = 0.0; step = 0.05; q0 = R.ring_rotation(sol, D, z, 0.0)
    path = [(0.0, z.copy(), q0['rot'])]
    while s < 1.0 - 1e-12 and step > 1e-4:
        t = min(1.0, s + step)
        guess = z if len(path) < 2 else z + (z - path[-2][1]) * (t - s) / (s - path[-2][0])
        q = R.ring_rotation(sol, D, guess, t)
        if q and np.hypot(q['x'] - guess[0], q['y'] - guess[1]) < 0.03 + 0 * step and abs(q['rot'] - path[-1][2]) < 0.15:
            s = t; z = np.array([q['x'], q['y']]); path.append((s, z, q['rot'])); step = min(0.1, step * 1.5); last = q
        else:
            step /= 2
    show = [path[i] for i in sorted(set(np.linspace(0, len(path) - 1, 7).astype(int)))]
    print(f"sol {k} D {D}: " + '  '.join(f"s {a:.3f} x {b[0]:.4f} rot {c:.3f}" for a, b, c in show) + (f"  | end trace {last['tr']:+.3f}" if s >= 1 - 1e-12 else f"  | LOST above s {s:.3f}"), flush=True)
