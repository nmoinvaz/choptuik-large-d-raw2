import sys, numpy as np
sys.path.insert(0, 'solver/rt')
import s_review as s
O = '/home/nathan/Source/out-srev'
d = s.setup(O + '/nc150', O + '/nc150_vec.npz', 'dd', 200)
Axx, PG = s.bordered_inverse(d)
Ax = Axx[0] + Axx[1]
rI = np.array([float(d['rsl'][i]) for i in d['idx']])
Ath = np.load(O + '/sw150/A.npy')
print('their A', Ath.shape, 'mine Axx', Ax.shape)
Ath = Ath[:-1, :-1]
M = rI[:, None] * Ax / rI[None, :]
dif = np.abs(Ath - M)
print('max|A_th - R Axx R^-1| / max|A| = %.3e' % (dif.max() / np.abs(M).max()))
print('2-norm-ish: rel Frobenius %.3e' % (np.linalg.norm(Ath - M) / np.linalg.norm(M)))
# weighted column-sum norm of the difference as in S (sum_j cw_j sum_i rw_i |dA_ij|)
cw = np.array([float(x) for x in d['cw'][0]]) if isinstance(d['cw'], tuple) else None
print('max|A| %.3e, max|dA| %.3e' % (np.abs(M).max(), dif.max()))
