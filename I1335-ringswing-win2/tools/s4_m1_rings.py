"""the two rings of solution 4's m = 1 pair, followed from the end down in D; run after s4_m1.py: s4_m1_rings.py BG D_END x y D_TARGET..."""
import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
import ring_resonance as R

bg, De, x, y = sys.argv[1], *map(float, sys.argv[2:5]); targets = [float(v) for v in sys.argv[5:]]
sol = R.Solution(4, bg)
M = R.ring_rotation(sol, De, (x, y), 1.0)['M']
v = np.linalg.svd(M - np.eye(2))[2][-1]                      # the direction in which the two rings part
D0 = De - 0.002; rings = []
for eps in (0.004, 0.008, 0.015, 0.025, -0.004, -0.008, -0.015, -0.025):
    q = R.ring_rotation(sol, D0, np.array([x, y]) + eps * v / abs(v[0] if abs(v[0]) > 0.05 else v[1]) , 1.0)
    if q and all(abs(q['x'] - a['x']) > 1e-4 or abs(q['y'] - a['y']) > 1e-3 for a in rings):
        rings.append(q)
    if len(rings) == 2:
        break
print(f'at D {D0:.5f}: ' + '; '.join(f"x {q['x']:.5f} y {q['y']:+.5f} trace {q['tr']:+.4f} rotation {q['rot']:.4f}" for q in rings), flush=True)
for k, q in enumerate(rings):
    D, path, step = D0, [(D0, np.array([q['x'], q['y']]))], 0.003
    for t in targets:
        while D > t + 1e-12 and step > 1e-5:
            nxt = max(t, D - step)
            g = path[-1][1] if len(path) < 2 else path[-1][1] + (path[-1][1] - path[-2][1]) * (nxt - D) / (D - path[-2][0])
            w = R.ring_rotation(sol, nxt, g, 1.0)
            if w and np.abs(np.array([w['x'], w['y']]) - g).max() < 0.02:
                D = nxt; path.append((D, np.array([w['x'], w['y']]))); last = w; step = min(0.02, step * 1.4)
            else:
                step /= 2
        print(f"  ring {k + 1} at D {D:.5f}: x {last['x']:.5f} y {last['y']:+.5f} trace {last['tr']:+.4f} rotation {last['rot']:.4f}" + ('' if abs(D - t) < 1e-9 else '  (not reached)'), flush=True)
