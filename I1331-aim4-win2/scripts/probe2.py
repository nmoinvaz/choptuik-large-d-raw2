import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A, one_strength as OS
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
y = np.linspace(0, 1, 801)
for k in (1, 2):
    for piece in (0, 8):
        s = T.Stored(SOL + '/' + T.FILES[k], piece)
        exact = s.phi(1.5 * y)
        print('solution', k, 'piece', piece, 'innermost domain X <', '%.2e' % s.core[0], ' interpolation error:', end=' ')
        for J in (60, 80, 120, 160):
            g = A.Flow(J)
            v = s.phi(1.5 * g.x)
            print('J %d %.1e' % (J, np.abs(OS.bary(g.x, g.bw, y) @ v - exact).max()), end='; ')
        print()
for k in (2,):
    for J in (80, 120, 160):
        for margin in (1.5, 1.2):
            f = A.Flow(J, 0.5)
            F = T.data(SOL, k, f, margin, 0)
            r = A.evolve(f, F, 0.55, stop_at=4, cutting=False)
            print('J', J, 'margin', margin, r['why'], 'zeros', [round(float(z['u']), 5) for z in r['zeros']], 'peaks', [round(float(z['peak']), 3) for z in r['zeros']], 'end', round(r['end'], 5), flush=True)
