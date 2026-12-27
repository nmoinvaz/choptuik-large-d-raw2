"""Chebyshev coefficients of a stored state, piece by piece, in quad-double: chtails.py STATE.npz..."""
import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, mpmath as mp, multidouble as md, log_colloc as lc, log_chain as ch, log_inputs as li
mp.mp.dps = 75
def dct(k):
    m = k - 1; T = [[mp.cos(mp.pi * i * j / m) * (mp.mpf(2) / m) * (mp.mpf(1) / 2 if i in (0, m) else 1) * (mp.mpf(1) / 2 if j in (0, m) else 1) for j in range(k)] for i in range(k)]   # row i: coefficient i
    p = md.qd_from_mp([v for r in T for v in r]); return lc.QD(*(np.reshape(v, (k, k)) for v in p))
for path in sys.argv[2:]:
    s, q, x = li.system(path); nf = s.nf; f = q.res(x); print(path.split("/")[-1], f"equations left at the cuts {f.max():.1e}", "four parts" if "rest" in np.load(path) else "two parts")
    a = lc.QD(*(v[:nf].reshape(2, 2 * s.K, s.N + 1) for v in x.p))
    for n, p in enumerate(q.loc):
        o, k = p[0], p[1] + 1; v = a[:, :, o:o + k]; c = (v.reshape(-1, k) @ dct(k).T).h.reshape(2, 2 * s.K, k); e = np.abs(c)
        z = lambda hs, d: e[:, hs, :][:, :, d].max(); low, mid, top = slice(0, 10), slice(s.K - 5, s.K + 5), slice(2 * s.K - 10, 2 * s.K); D = [slice(max(0, int(g * k) - 3), int(g * k)) for g in (.25, .5, .75, 1)]
        print(f"  piece {n} ({k} points): low harmonics " + " ".join(f"{z(low, d):.0e}" for d in D) + "  middle " + " ".join(f"{z(mid, d):.0e}" for d in D) + "  top " + " ".join(f"{z(top, d):.0e}" for d in D), flush=True)
