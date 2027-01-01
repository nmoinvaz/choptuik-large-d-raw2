# float64: the two sides of a split found by sides.py, rerun at other horizon thresholds, and their difference at equal u
# python labels.py m3/NAME.log [--mutate=swap]
import sys, json, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4b/solver/matter')
import aim_tune_d4 as T, aim_tune as A
words = [v for v in sys.argv[1:] if not v.startswith('--')]
d = json.loads(open(words[0]).read().splitlines()[-1])
T.FRAME, T.LIVE = d['k'] * T.FRAME, d['k'] * T.LIVE
R = dict(np.load('refs240/refs_J240.npz'))
f = A._flow(d['J'])
F0 = A.start(R, f, 2, d['mode'], d['eps'], d['margin'])
ps = [float(d['p_lo']), float(d['p_hi'])]
if '--mutate=swap' in sys.argv:
    ps = ps[::-1]
keep = True
for bh in (0.8, 0.9, 0.95):
    r = [A.evolve(f, f.load(F0, p), 0.55, bh=bh, sample=1) for p in ps]
    why = [v['why'] for v in r]
    keep &= why == d['why']
    print(f"bh {bh}: below {why[0]} at u {r[0]['end']:.9f} with 2m/r {r[0]['record'][-1][3]:.4f}; above {why[1]} at u {r[1]['end']:.9f} with 2m/r {r[1]['record'][-1][3]:.4f}")
a, b = [np.array(v['record']) for v in r]
end = min(a[-1, 0], b[-1, 0])
for back in (1e-3, 1e-4, 1e-5, 1e-6, 0):
    u = np.linspace(a[0, 0], end - back, 20000)
    gap = max(np.max(np.abs(np.interp(u, a[:, 0], a[:, c]) - np.interp(u, b[:, 0], b[:, c])) / (np.abs(np.interp(u, a[:, 0], a[:, c])) + 1)) for c in (1, 3))
    print(f"   largest difference of phi at the center and of 2m/r, up to {back:.0e} before the end: {gap:.1e}")
print("sides keep their labels" if keep else "sides change their labels with the threshold")
sys.exit(0 if keep else 1)
