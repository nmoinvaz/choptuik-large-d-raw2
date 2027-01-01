import numpy as np, sys
from cx import own
def newton(a, o, K, n=30):
    for _ in range(n):
        f = own(a, o, K); h = 1e-6
        fa, fo = (own(a + h, o, K) - own(a - h, o, K)) / 2 / h, (own(a, o + h, K) - own(a, o - h, K)) / 2 / h
        J = np.array([[fa.real, fo.real], [fa.imag, fo.imag]]); d = np.linalg.solve(J, [-f.real, -f.imag])
        d *= min(1, 0.05 / np.abs(d).max()); a, o = a + d[0], o + d[1]
        if np.abs(d).max() < 1e-12: break
    return a, o, np.linalg.det(J) / abs(fa * fo), np.abs(d).max(), f
for g in ((0.71, 3.979), (0.83, 4.42), (0.93, 4.72), (0.98, 5.03), (1.03, 5.25), (1.07, 5.45), (1.1, 5.6)):
    print(*["%d: %.9f %.9f J%+.2f d%.0e;" % ((K,) + newton(*g, K)[:4]) for K in (120, 200, 320)], flush=True)
