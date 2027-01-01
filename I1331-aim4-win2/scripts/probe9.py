import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
f = A.Flow(160, 0.5)
for k in (1, 2, 3):
    ab = []
    for j in range(24):
        F = T.data(SOL, k, f, 1.5, j)
        R = 1 / 1.5
        a = R * (f.D0 @ F)
        b = R * R * (f.D0 @ f.rhs(F)[0])
        ab.append((a, b))
    a, b = np.array(ab).T
    print('solution', k, 'max |a| %.3f, max |b| %.2f' % (np.abs(a).max(), np.abs(b).max()))
    for c in (1.0, 1.5, 2.0, 3.0):
        Q = np.maximum(np.sqrt(np.abs(b)), c * np.abs(a))
        Q2 = np.sqrt(np.abs(b) + (c * a) ** 2)
        print('   c %.1f  max-rule %.2f .. %.2f (x%.1f)   sum-rule %.2f .. %.2f (x%.1f)' % (c, Q.min(), Q.max(), Q.max() / Q.min(), Q2.min(), Q2.max(), Q2.max() / Q2.min()))
    print('   a:', ' '.join('%.2f' % v for v in a))
    print('   b:', ' '.join('%.1f' % v for v in b))
