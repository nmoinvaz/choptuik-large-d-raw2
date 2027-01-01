"""what a run does against its strength, float64: python outcome.py EPS [MODE] [--k=K] [--j=J] [p ...]; no p: -0.1 to 0.1 in 40 steps.
K widens the domain at every cut."""
import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
opt = dict(v[2:].split('=') for v in sys.argv[1:] if v.startswith('--'))
words = [v for v in sys.argv[1:] if not v.startswith('--')]
eps, mode = float(words[0]), int(words[1])
ps = [float(v) for v in words[2:]] or list(np.linspace(-0.1, 0.1, 41))
K, J = float(opt.get('k', 1)), int(opt.get('j', 160))
R = dict(np.load('refs240/refs_J240.npz'))
f = A._flow(J)
margin = float(opt.get('margin', 1))
F0 = A.start(R, f, 2, mode, eps, margin)
if K != 1:
    frame, live = A.frame, A.live
    A.frame = lambda *a: K * frame(*a)
    A.live = lambda *a: K * live(*a)
print(f"# solution 2, mode {mode}, eps {eps:+.0e}, J {J}, domain times {K:g}, initial data to {margin:g}; top = largest 2m/r of the whole run, last = at its end")
print(f"{'p':>23s} {'outcome':8s} {'u_end':>9s} {'top':>6s} {'last':>7s} {'last s':>8s} zeros  gap ratios")
def one(p):
    r = A.evolve(f, f.load(F0, p), 0.55, sample=10)
    z, rec = r['zeros'], np.array(r['record'])
    ratios = ' '.join(f"{float(z[i]['gap'] / z[i - 1]['gap']):.3f}" for i in range(1, min(len(z), 12)))
    print(f"{p:23.15e} {r['why']:8s} {r['end']:9.6f} {r['top']:6.3f} {rec[-1, 3]:7.4f} {rec[-1, 4]:8.1e} {len(z):5d}  {ratios}", flush=True)
    return r['why']
if 'bisect' in opt:            # between a run with no horizon and one with a horizon
    lo, hi = [float(v) for v in opt['bisect'].split(',')]
    while (lo + hi) / 2 not in (lo, hi):
        p = (lo + hi) / 2
        w = one(p)
        lo, hi = (p, hi) if (w == 'disperse' if 'disperse' in opt else w != 'collapse') else (lo, p)
else:
    for p in ps:
        one(p)
