"""full-equation rotation numbers of the rays the grid search found (CSV of ring_map.py pairs); run: s1_rot.py BG CSV..."""
import sys, csv, numpy as np
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
import ring_resonance as R
sol = R.Solution(1, sys.argv[1])
for f in sys.argv[2:]:
    for r in csv.DictReader(open(f)):
        D = float(r['D']); z = (float(r['x']), float(r['y']))
        q = R.ring_rotation(sol, D, z, 1.0)
        print(f"D {D:.6f} x {z[0]:.6f} y {z[1]:+.5f} trace (search) {float(r['trace']):+.4f} " + (f"| trace {q['tr']:+.4f} rotation {q['rot']:.5f}" if q else '| not closed here'), flush=True)
