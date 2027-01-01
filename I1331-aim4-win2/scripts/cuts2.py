"""domain, edge speed and cuts along one run: python cuts2.py K margin eps mode p [LIVEK]"""
import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
K, margin, eps, mode, p = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
T.FRAME, T.LIVE = 20 * K, 24 * K * float(sys.argv[6] if len(sys.argv) > 6 else 1)
R = dict(np.load('refs240/refs_J240.npz'))
f = A._flow(160)
F0 = A.start(R, f, 2, mode, eps, margin)
state = dict(cut=1.0, n=0)
log = []
cut, step = f.cut, f.step
def logged(F, lam):
    state['cut'] *= lam.real
    return cut(F, lam)
def stepped(F, ls, u, h):
    out = step(F, ls, u, h)
    state['n'] += 1
    v = T.rate(f, F, ls)
    log.append((state['n'], u.real, np.exp(ls.real), state['cut'], v[0].real, v[1].real, out[3].real.max()))
    return out
f.cut, f.step = logged, stepped
r = A.evolve(f, f.load(F0, p), 0.55)
print(r['why'], 'u_end %.6f' % r['end'], 'zeros u', [round(float(z['u']), 6) for z in r['zeros']], 'all cuts %.3e' % state['cut'])
print('   step      u         s       cuts so far   phi_r(0)    dphi_r/du   LIVE/Q/s  2m/r')
for row in log[:: max(len(log) // 25, 1)] + [log[-1]]:
    n, u, s, c, a, b, m = row
    print('  %6d %.6f %.3e %.3e %+.3e %+.3e %.2f %.3f' % (n, u, s, c, a, b, T.LIVE / np.sqrt(abs(b) + 4 * a * a), m))
