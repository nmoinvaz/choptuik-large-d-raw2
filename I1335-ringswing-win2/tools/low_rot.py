import sys, csv, numpy as np
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
import ring_resonance as R

BG = 'D:/choptuik-ringswing-out/bg/low'
rows = [r for r in csv.DictReader(open('D:/choptuik-ringswing/solver/newmath/ring_map_small.csv'))]
sols = {k: R.Solution(k, BG) for k in (2, 3)}
want = {2: [3.01, 3.02, 3.045, 3.046, 3.047, 3.0475], 3: [3.006, 3.0065, 3.01, 3.012146, 3.0145, 3.0165, 3.0175, 3.0185, 3.02]}
for k in (2, 3):
    for D in want[k]:
        seen = []
        for r in rows:
            if int(r['solution']) != k or abs(float(r['D']) - D) > 1e-6:
                continue
            z = (float(r['x']), float(r['y']))
            if any(abs(z[0] - a) < 1e-4 and abs(z[1] - b) < 1e-3 for a, b in seen):
                continue
            seen.append(z)
            try:
                q = R.ring_rotation(sols[k], D, z, 1.0)
            except Exception as e:
                q = None
            if q:
                print(f"sol {k} D {D:.6f} x {z[0]:.5f} y {z[1]:+.4f} table trace {float(r['trace']):+.3f} turns {float(r['turns']):.3f} | here trace {q['tr']:+.3f} rotation {q['rot']:.4f} x {q['x']:.5f}", flush=True)
            else:
                print(f"sol {k} D {D:.6f} x {z[0]:.5f} trace {float(r['trace']):+.3f}: not closed here", flush=True)
