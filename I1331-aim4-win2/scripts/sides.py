# float64: the split between runs with and without a horizon, and how its two sides differ
# python sides.py MODE EPS LO HI [--j=240] [--k=2] [--margin=1.75] [--bh=0.8] [--out=NAME]
import sys, json, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4b/solver/matter')
import aim_tune_d4 as T, aim_tune as A
opt = dict(v[2:].split('=') for v in sys.argv[1:] if v.startswith('--'))
words = [v for v in sys.argv[1:] if not v.startswith('--')]
mode, eps, lo, hi = int(words[0]), float(words[1]), float(words[2]), float(words[3])
J, K, margin, bh = int(opt.get('j', 240)), float(opt.get('k', 2)), float(opt.get('margin', 1.75)), float(opt.get('bh', 0.8))
T.FRAME, T.LIVE = K * T.FRAME, K * T.LIVE
R = dict(np.load('refs240/refs_J240.npz'))
f = A._flow(J)
F0 = A.start(R, f, 2, mode, eps, margin)
run = lambda p: A.evolve(f, f.load(F0, p), 0.55, bh=bh, sample=1)
a, b = run(lo), run(hi)
assert a['why'] != 'collapse' and b['why'] == 'collapse', (a['why'], b['why'])
steps = 0
while (lo + hi) / 2 not in (lo, hi):
    p = (lo + hi) / 2
    r = run(p)
    steps += 1
    if r['why'] == 'collapse':
        hi, b = p, r
    else:
        lo, a = p, r
ra, rb = np.array(a['record']), np.array(b['record'])
n = min(len(ra), len(rb))
d = np.max(np.abs(ra[:n, 1:3] - rb[:n, 1:3]) / (np.abs(ra[:n, 1:3]) + 1), axis=1)
apart = int(np.argmax(d > 1e-9)) if (d > 1e-9).any() else -1
out = dict(mode=mode, eps=eps, J=J, k=K, margin=margin, bh=bh, steps=steps, p_lo=repr(lo), p_hi=repr(hi),
           why=[a['why'], b['why']], end=[a['end'], b['end']], last_mu=[float(ra[-1, 3]), float(rb[-1, 3])],
           zeros=[len(a['zeros']), len(b['zeros'])], rows=[len(ra), len(rb)], largest_difference=float(d.max()), first_row_apart=apart,
           gap_ratios=[float(a['zeros'][i]['gap'] / a['zeros'][i - 1]['gap']) for i in range(1, len(a['zeros']))])
print(json.dumps(out))
np.savez_compressed(f"m3/{opt.get('out', 'side')}.npz", lo=ra, hi=rb)
