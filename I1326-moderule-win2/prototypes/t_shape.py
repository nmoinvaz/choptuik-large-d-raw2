import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-moderule/solver/inner_conv')
import ladder_law as law
for path in sys.argv[1:]:
    t = open(path).read().split()
    M, J = int(t[0]), int(t[1]); w = float(t[3])
    K = (M + 1) // 2
    Y = np.array([float(v) for v in t[4:4 + 2 * K]]).reshape(K, 2)
    L = float((Y ** 2).sum() / 2)
    k = law.brentq(lambda k: law.power(k) - L / w**2, 1e-4, 0.8)
    print(path.split('/')[-1], 'M', M, 'J', J, 'omega %.15f half_mean_F2 %.6f k %.15f' % (w, L, k))
