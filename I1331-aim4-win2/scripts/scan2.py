"""what the runs do against p - p0: python scan2.py MODE EPS p0 d..."""
import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
mode, eps, p0 = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
R = dict(np.load('refs240/refs_J240.npz'))
f = A._flow(160)
F0 = A.start(R, f, 2, mode, eps, 1.0)
for d in [float(v) for v in sys.argv[4:]]:
    r = A.evolve(f, f.load(F0, p0 + d), 0.55, sample=10)
    z = r['zeros']; rec = np.array(r['record'])
    print(f"p0{d:+.1e} {r['why']:8s} u_end {r['end']:.6f} top {r['top']:.3f} last 2m/r {rec[-1,3]:.4f} last s {rec[-1,4]:.1e} zeros {len(z)}",
          'ratios', [round(float(z[i]['gap'] / z[i - 1]['gap']), 3) for i in range(1, len(z))][:8])
