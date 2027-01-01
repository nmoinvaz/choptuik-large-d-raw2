import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
for J in (240, 320):
    f = A.Flow(J, 2.0); A._FLOWS[J] = f
    p = T.before_zero(SOL, 3)
    F = T.data(SOL, 3, f, 1.8, p)
    r = A.evolve(f, F, 0.55, stop_at=1, cutting=False)
    z = r['zeros']
    if not z:
        print('J', J, r['why']); continue
    S = z[0]['S']
    lam = T.frame(f, 0, S, 0.0, 0.0)
    print('J', J, 'zero u %.5f' % z[0]['u'], 'frame over domain %.4f' % lam, flush=True)
    # the past light cone in units of the data's domain, by the gap of the next zero
    for k in (1.0, 0.6, 0.4, 0.3):
        if lam / k > 1: continue
        S1 = f.cut(S, lam / k); S1 = S1 - S1[0]
        for c in (0.9, 0.5):
            r2 = A.evolve(f, S1, 0.55, stop_at=1, always=True)
            break
        if r2['zeros']:
            z2 = r2['zeros'][0]
            d = -2 * np.log(z2['dom'] / (lam / k / (lam / k)) ) if False else None
            print('   domain %.2f frames: next zero gap %.5f, next frame over this domain %.5f' % (1 / k, z2['gap'], z2['dom']), flush=True)
        else:
            print('   domain %.2f frames: %s' % (1 / k, r2['why']))
