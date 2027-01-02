"""join.py K M: degree-18 fit miss of the start's H next to the cone, and where along ln X it is, with M points in the march"""
import sys, numpy as np
k, M = int(sys.argv[1]), int(sys.argv[2])
sys.path.insert(0, '/Users/nathan/Worktrees/choptuik-large-d/readme/solver/newmath')
sys.argv = ['x']
import march_start as ms, march_from_center as m, flow_period as fp
m.POINTS[k] = M
d = ms.Data(k)
y = -.2 - .2 * np.cos(np.pi * np.arange(400) / 399)
worst = (0, 0, 0)
for j in range(d.S):
    v = d(j * d.h / d.S)(np.exp(y))
    r = np.abs(fp.CHEB.chebval(y / .2 + 1, fp.CHEB.chebfit(y / .2 + 1, v, 18)) - v)
    if r.max() > worst[0]: worst = (r.max(), y[r.argmax()], j)
th, steps, _ = m.march(*m.read(k), M, marks=(0.99,), keep=True)
print(k, M, 'miss %.1e at ln X = %.4f, piece %d; the march ends at X = %.5f to %.5f' % (*worst, steps[-1][1].min(), steps[-1][1].max()))
