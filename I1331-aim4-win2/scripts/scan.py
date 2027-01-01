"""what the runs do against p: python scan.py SOL MODE EPS J p..."""
import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
sol, mode, eps, J = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
R = dict(np.load('refs240/refs_J240.npz'))
f = A._flow(J)
F0 = A.start(R, f, sol, mode, eps, float(__import__("os").environ.get("MARGIN", "1.0")))
for p in [float(v) for v in sys.argv[5:]]:
    r = A.evolve(f, f.load(F0, p), 0.55, sample=10)
    z = r['zeros']
    rec = np.array(r['record'])
    print(f"p {p:+.3e} {r['why']:8s} u_end {r['end']:.4f} top {r['top']:.3f} zeros {len(z)}", 'u', [round(float(v['u']), 5) for v in z][:6],
          'gap ratio', [round(float(z[i]['gap'] / z[i - 1]['gap']), 4) for i in range(1, len(z))][:6], 'peak', [round(float(v['peak']), 2) for v in z][:6], 's end %.1e' % rec[-1, 4])
