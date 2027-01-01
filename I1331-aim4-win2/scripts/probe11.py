import sys, time, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
keep = {}
for J in (160, 200, 240):
    for c in (2.0, 1.0):
        f = A.Flow(J, c); A._FLOWS[J] = f
        t = time.time()
        S = T.guess(SOL, 2, f, 0.55)
        r = A.evolve(f, S, 0.55, stop_at=1, always=True)
        if not r['zeros']:
            print('J', J, 'c', c, r['why']); continue
        z = r['zeros'][0]
        print('J', J, 'c', c, 'Delta %.6f (stored 7.696309)' % (-2 * np.log(z['dom'])), 'gap %.6f |M-S| %.2e' % (z['gap'], np.abs(z['S'] - S).max()), 'cone %.3f' % A.cone_x(f, S, 0.55), '%.1fs' % (time.time() - t), flush=True)
