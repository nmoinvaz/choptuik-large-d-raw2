import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
from scipy.interpolate import AAA
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
X = np.linspace(0, 2.0, 400)
Y = np.linspace(0, 5.0, 501)
for k in (1, 2):
    p = T.before_zero(SOL, k)
    s = T.Stored(SOL + '/' + T.FILES[k], p)
    v = s.phi(X)
    got = []
    for top, rtol in ((1.6, 1e-11), (2.0, 1e-11), (2.0, 1e-9), (1.6, 1e-13)):
        m = X <= top
        a = AAA(X[m], v[m], rtol=rtol)
        poles = a.poles()
        near = poles[(np.abs(poles.imag) < 0.2) & (poles.real > 0) & (poles.real < 5)]
        got.append(a(Y).real)
        print('solution', k, 'fit to X', top, 'rtol', rtol, 'poles near [0,5]:', np.round(near, 3)[:4], 'phi(3) %.8f phi(5) %.8f' % (got[-1][300], got[-1][500]))
    for g in got[1:]:
        d = np.abs(g - got[0])
        print('   differs from the first by %.1e to X 2.5, %.1e to 4.3, %.1e to 5' % (d[Y <= 2.5].max(), d[Y <= 4.3].max(), d.max()))
