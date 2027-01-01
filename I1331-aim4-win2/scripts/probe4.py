import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
f = A.Flow(120, 0.5)
for k in (1, 2, 3):
    j = T.before_zero(SOL, k, lead=0)
    for p in (j - 1, j):
        F = T.data(SOL, k, f, 1.5, p % 24)
        d = f.D0 @ f.rhs(F)[0]
        print('solution', k, 'slice', p, 'cen %.4f' % (f.D0 @ F), 'slope %.4f' % d, 'x_c sqrt|slope| %.4f' % (np.sqrt(abs(d)) / 1.5))
