# the rule with the stored c0 continued past |v| = 1 by a Pade approximant: t_pade.py K J L[,L]
exec(open('D:/choptuik-moderule-out/t_real.py').read().split("sol = solve_ivp")[0].replace('float(ARGS[2]) if len(ARGS) > 2 else 3.0', '3.0'))
from flint import arb_mat
c_arb, _ = MT.background(st, J)
def pade(L):
    A = arb_mat([[c_arb[L + i - j] for j in range(1, L + 1)] for i in range(1, L + 1)])
    b = arb_mat([[-c_arb[L + i]] for i in range(1, L + 1)])
    q = [arb(1)] + [v for v in A.solve(b, algorithm='approx').entries()]
    p = [sum((q[j] * c_arb[n - j] for j in range(n + 1)), arb(0)) for n in range(L + 1)]
    return np.array([float(v.mid()) for v in p]), np.array([float(v.mid()) for v in q])
from numpy.polynomial.polynomial import polyval
Ls = [int(v) for v in ARGS[2].split(',')]
for m in (k - 2, 0):
    lam, t1, t2 = out[m]
    S1 = w * w * t1 / 2
    print(f'm {m}: far S = {S1:.3f}')
    for f in (0.1, 0.25, 0.5, 0.75, 1.0):
        S = f * S1; v = S / (S + ap)
        vals = []
        for L in Ls:
            p, q = pade(L); vals.append(polyval(v, p) / polyval(v, q))
        cl = closed_c(S)
        print(f'   f {f:4.2f} closed {cl:.4f}  (stored - closed) omega^2 ' + '  '.join(f'[{L}] {complex((x-cl)*w*w):.4f}' for L, x in zip(Ls, vals)))
