"""the start's error by unknown, against the solved state"""
import sys; sys.path.insert(0, "tool9"); import numpy as np, log_chain as ch, log_colloc as lc, mpmath as mp
f, g, D, spec = sys.argv[1:5]; M, N, ue, u0 = spec.split(":")
s = ch.Pieces(D, int(M), N, ue, u0, "n1"); x = lc.start(s, f); gam = s.gam.copy(); t, xt = lc.load(g, ch.Pieces); print("bend coefficients differ by", np.abs(gam - t.gam).max(), "of", np.abs(gam).max()); y, z, l, w = s.unpack(x); a, b, c, v = t.unpack(xt)
print("Delta", 1 / 1, "w", (w - v).h, "l", " ".join(f"{q:.0e}" for q in np.abs((l - c).h)[:20])); 
for n, (o, k, *_) in enumerate(s.loc):
    A = lc.dd(lc.cheb(k)[3]); i = slice(o, o + k + 1); d = [(p[:, i] - q[:, i]) for p, q in ((y, a), (z, b))]; m = np.max([np.abs((v @ A.T).h).max(0) for v in d], 0); print(n, "max difference", f"{max(np.abs(v.h).max() for v in d):.1e}", "coefficients", " ".join(f"{q:.0e}" for q in m[::4]), "harmonics", " ".join(f"{q:.0e}" for q in np.abs(d[0].h).max(1)[::6]))
