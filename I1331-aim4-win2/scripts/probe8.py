import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
for J in (80, 120, 160):
    f = A.Flow(J, 0.5); A._FLOWS[J] = f
    S = T.guess(SOL, 1, f, 0.55)
    r = A.evolve(f, S, 0.55, stop_at=1, always=True)
    z = r['zeros'][0]; M = z['S']
    y = np.array([0, 0.05, 0.1, 0.15, 0.2, 0.24, 0.35, 0.5, 0.7, 1.0])
    d = A.OS.bary(f.x, f.bw, y) @ (M - S)
    print('J', J, 'cen S %.2e' % (f.D0 @ S), 'gap %.6f' % z['gap'], 'Delta %.5f' % (-2 * np.log(z['dom'])), 'M-S at x:', ' '.join('%.2f:%.1e' % (a, b) for a, b in zip(y, d)), flush=True)
    r2 = A.evolve(f, M, 0.55, stop_at=1, always=True)
    z2 = r2['zeros'][0] if r2['zeros'] else None
    if z2: print('   second map: gap %.6f Delta %.5f |M2-M| %.1e inside %.1e' % (z2['gap'], -2 * np.log(z2['dom']), np.abs(z2['S'] - M).max(), np.abs(z2['S'] - M)[f.x < 0.25].max()))
    else: print('   second map', r2['why'])
