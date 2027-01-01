import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
for k in (1, 2, 3):
    n = T.Stored(SOL + '/' + T.FILES[k]).pieces
    v = []
    core = []
    for j in range(n):
        s = T.Stored(SOL + '/' + T.FILES[k], j)
        h = s.H(np.array([0.0, 1e-5]))
        v.append(abs(h[1] - h[0]) / 1e-5)
        core.append(s.core[0])
    print('solution', k, "largest |H'(0)| %.3f" % max(v), "least %.3f" % min(v), 'smallest core %.2e' % min(core))
