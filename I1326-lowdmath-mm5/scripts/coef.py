"""Chebyshev coefficients of a start state on each piece: where they stop falling"""
import sys; sys.path.insert(0, "tool10"); import numpy as np, log_chain as ch, log_colloc as lc, mpmath as mp
f, D, spec = sys.argv[1:4]; M, N, ue, u0 = spec.split(":"); mp.mp.dps = 50
if u0 == "auto": u0 = f"{lc.CENTER / lc.near_scale(D, M, ue, f):.3g}"
s = ch.Pieces(D, int(M), N, ue, u0, "n1"); x = lc.start(s, f); y, z, l, w = s.unpack(x); print(s.degrees, "u0", s.u0)
for n, (o, k, *_) in enumerate(s.loc):
    A = lc.dd(lc.cheb(k)[3]) if not hasattr(lc.cheb(k)[3], "h") else lc.cheb(k)[3]; c = np.max([np.abs((v[:, o:o + k + 1] @ A.T).h).max(0) for v in (y, z)], 0); print(n, k, " ".join(f"{v:.0e}" for v in c[::4]), "last", f"{c[-1]:.0e}")
