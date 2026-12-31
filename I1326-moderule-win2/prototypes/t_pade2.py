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
print('branch point S =', -C.th0 * (2 / w ** 2) / C.us * 0 - float(C.us) * w * w / 2, ' radius of the series: Re S >', -ap / 2)
for S in (-0.05, -0.1, -0.14, -0.18, -0.21):
    v = S / (S + ap)
    vals = []
    for L in Ls:
        p, q = pade(L); vals.append(polyval(v, p) / polyval(v, q))
    cl = closed_c(S)
    print(f' S {S:6.2f} v {v:6.2f} closed {cl.real:.4f}  (stored - closed) omega^2 ' + '  '.join(f'[{L}] {float((x - cl).real) * w * w:+.4f}' for L, x in zip(Ls, vals)), flush=True)
