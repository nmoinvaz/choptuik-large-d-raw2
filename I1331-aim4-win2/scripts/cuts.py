"""every cut of one run: python cuts.py MARGIN LIVE p"""
import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
margin, T.LIVE, p = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
R = dict(np.load('refs240/refs_J240.npz'))
f = A._flow(160)
F0 = A.start(R, f, 2, 2, 1e-3, margin)
log = []
def live(g, F, ls):
    lam = T.live(g, F, ls)
    if 0 < lam / np.exp(ls.real) < 0:
        pass
    return lam
cut = f.cut
def logged(F, lam):
    log.append((lam, F))
    return cut(F, lam)
f.cut = logged
r = A.evolve(f, f.load(F0, p), 0.55, sample=1)
rec = r['record']
total = np.prod([l.real for l, _ in log])
print(r['why'], 'u_end %.5f' % r['end'], 'zeros u', [round(float(z['u']), 5) for z in r['zeros']], 'cuts', len(log), 'product of all cuts %.3e' % total)
s = 1.0
for i, (lam, F) in enumerate(log[:12]):
    print('  cut %d by %.4f  phi_r(0) %.3f' % (i, lam.real, f.cen(F).real))
rest = [l.real for l, _ in log[12:]]
if rest:
    print('  later cuts: least %.4f, product %.3e' % (min(rest), np.prod(rest)))
