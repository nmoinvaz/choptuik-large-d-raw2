import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
f = A.Flow(80)
p = T.before_zero(SOL, 1)
F = T.data(SOL, 1, f, 1.5, p)
r = A.evolve(f, F, 0.55, stop_at=4, cutting=False, sample=20)
print('start slice', p, r['why'], 'zeros u', [round(float(z['u']), 5) for z in r['zeros']], 'gap', [round(float(z['gap']), 5) for z in r['zeros']], 's', [round(float(np.exp(z['ls'])), 5) for z in r['zeros']])
for i, z in enumerate(r['zeros']):
    v = f.D0 @ f.rhs(z['S'])[0]
    print(' zero', i + 1, 'frame/domain %.3f' % (26 / np.sqrt(abs(v))), 'peak %.3f' % z['peak'], 'phi max %.3f' % np.abs(z['S']).max())
S = r['zeros'][1]['S']
for lam in (1.0,):
    r2 = A.evolve(f, S, 0.55, stop_at=3, cutting=True, sample=5)
    rec = np.array(r2['record'])
    print('from zero 2:', r2['why'], [(round(float(z['u']), 5), round(float(z['gap']), 5), round(float(z['dom']), 5), round(float(np.exp(z['ls'])), 5)) for z in r2['zeros']], 'end', r2['end'], 'top', r2['top'])
