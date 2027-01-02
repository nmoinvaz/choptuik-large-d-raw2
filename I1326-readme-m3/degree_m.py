"""degree.py K N [points]: march_start's writer with a degree-N polynomial next to the cone in place of degree 10"""
import sys, numpy as np
k, N = int(sys.argv[1]), int(sys.argv[2])
sys.path.insert(0, '/Users/nathan/Worktrees/choptuik-large-d/readme/solver/newmath')
sys.argv = ['x', '--pieces=%s' % (sys.argv[4] if len(sys.argv) > 4 else 20)]
import march_start as ms
import flow_period as fp
if len(sys.argv) > 3: pass
fit = fp.CHEB.chebfit
def higher(x, v, deg):
    c = fit(x, v, N)
    miss = np.abs(fp.CHEB.chebval(x, c) - v).max()
    higher.worst = max(higher.worst, miss)
    return c
higher.worst = 0
fp.CHEB.chebfit = higher
ms.m.KW['points'] = '256'; ms.m.POINTS[k] = 256; d = ms.Data(k); fp.Saved = lambda path: d
fp.start('march', f'/Users/nathan/Source/out-readme/run/start{k}_d{N}.txt')
print('largest miss of the degree-%d fit %.1e' % (N, higher.worst))
