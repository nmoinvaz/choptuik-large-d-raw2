import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A, one_strength as OS
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
p = T.before_zero(SOL, 1)
y = np.linspace(0, 1, 2001)
fine = T.data(SOL, 1, A.Flow(320), 4.5, p)
g320 = A.Flow(320)
for J in (60, 80, 120, 160):
    f = A.Flow(J, 0.5)
    F = T.data(SOL, 1, f, 4.5, p)
    err = np.abs(OS.bary(f.x, f.bw, y) @ F - OS.bary(g320.x, g320.bw, y) @ fine).max()
    r = A.evolve(f, F, 0.55, stop_at=3, cutting=False)
    z = r['zeros']
    print('J', J, 'data error %.1e' % err, r['why'], 'zeros', [round(float(v['u']), 6) for v in z], 'ratio', [round(float(z[i]['gap'] / z[i - 1]['gap']), 6) for i in range(1, len(z))], 'frame/domain', ['%.3f' % T.frame(f, 0, v['S'], 0, 0) for v in z], flush=True)
