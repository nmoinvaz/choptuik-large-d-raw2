import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
from concurrent.futures import ProcessPoolExecutor
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
if __name__ == '__main__':
    with ProcessPoolExecutor(6, initializer=T.setup) as ex:
        for c in (1.0, 0.25):
            f = A.Flow(80, c)
            S = T.guess(SOL, 1, f, 0.55, 1.5)
            A._FLOWS[80] = f
            r = A.evolve(f, S, 0.55, stop_at=1, always=True)
            M = r['zeros'][0]['S']; lam = 0.55 * r['zeros'][0]['gap']
            B, P = A.basis(f, 40)
            cols = []
            for k in range(B.shape[1]):
                z = A.evolve(f, S + 1e-30j * B[:, k], 0.55, stop_at=1, always=True)['zeros'][0]
                cols.append(P @ (z['S'].imag / 1e-30))
            w = np.linalg.eigvals(np.array(cols).T)
            w = w[np.argsort(-np.abs(w))]
            print('c', c, 'Delta', -2 * np.log(lam), '|M-S|', np.abs(M - S).max(), 'eig', ' '.join('%.4g%+.3gi' % (e.real, e.imag) for e in w[:6]), flush=True)
    for piece in range(24):
        s = T.Stored(SOL + '/' + T.FILES[2], piece)
        v = np.diff(s.H(np.array([0.0, 1e-4])))[0] / 1e-4
        print(piece, '%.3g' % v, end='; ')
    print()
    f = A.Flow(80, 0.25)
    for piece in (0, 6, 12, 18):
        F = T.data(SOL, 2, f, 1.5, piece)
        r = A.evolve(f, F, 0.55, stop_at=4, cutting=False, sample=50)
        rec = np.array(r['record'])
        print('piece', piece, r['why'], 'zeros', [round(float(z['u']), 5) for z in r['zeros']], 'end', round(r['end'], 5), 'top', round(r['top'], 3), 'phi0', rec[0, 1].round(3), '->', rec[-1, 1].round(3))
