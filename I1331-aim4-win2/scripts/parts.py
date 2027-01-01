# float64: at what rate the two sides of a split part, on the states at their zeros.  python parts.py m3/NAME.log [--mutate=same]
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
if '--mutate=same' in sys.argv:         # two copies of one side: no difference, no end apart
    ps = [ps[0], ps[0]]
a, b = [A.evolve(f, f.load(F0, p), 0.55, bh=d['bh'], sample=1) for p in ps]
gap = []
for i, (x, y) in enumerate(zip(a['zeros'], b['zeros'])):
    gap.append(float(np.max(np.abs(np.real(x['S']) - np.real(y['S']))) / np.max(np.abs(np.real(x['S'])))))
    print(f"  zero {i + 1}: gap {float(np.real(x['gap'])):.3e}  states differ by {gap[-1]:.1e}")
ends = [float(a['record'][-1][3]), float(b['record'][-1][3])]
print(f"  last 2m/r: below {ends[0]:.4f}, above {ends[1]:.4f}; ends {a['why']} / {b['why']}")
parted = a['why'] == 'disperse' and b['why'] == 'collapse'
print("a border: one side disperses, the other forms a horizon" if parted else "no border: the two sides do not end apart")
sys.exit(0 if parted else 1)
