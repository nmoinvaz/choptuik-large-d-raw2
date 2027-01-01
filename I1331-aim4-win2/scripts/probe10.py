import sys, time, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
for J, c in ((80, 1.0), (120, 1.0), (160, 1.0), (160, 2.0)):
    f = A.Flow(J, c); A._FLOWS[J] = f
    t = time.time()
    S = T.guess(SOL, 1, f, 0.55)
    for it in range(1):
        r = A.evolve(f, S, 0.55, stop_at=1, always=True)
        if not r['zeros']:
            print('J', J, 'c', c, r['why']); break
        z = r['zeros'][0]
        print('J', J, 'c', c, 'Delta %.6f (stored 3.445452)' % (-2 * np.log(z['dom'])), 'gap %.6f |M-S| %.1e' % (z['gap'], np.abs(z['S'] - S).max()), '%.1fs' % (time.time() - t), flush=True)
