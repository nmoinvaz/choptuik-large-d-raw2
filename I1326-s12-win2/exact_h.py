"""log_chain.exact's central difference at several steps h (scratch): truncation falls as h^2"""
import sys
import numpy as np
import log_chain as C
a = "12", 9, "3x5+6", "1.3", "0.08", "n1"
s, q = C.Pieces(*a), C.Pieces(*a, num=C.lc.qd)
x = C.lc.start(s, sys.argv[1]); s.join(x); q.bends(s.gam); q.k = [C.lc.quad(k) for k in s.k]
X = C.lc.quad(x); f, Jq = q.res(X, True); v = C.lc.quad(np.random.default_rng(0).normal(size=s.size + 1))
for e in (65, 66, 67, 68, 70):
    w = v * 2.0 ** -e
    d = ((q.res(X + w) - q.res(X - w)) * 2.0 ** (e - 1) - (Jq @ v[:, None])[:, 0]).max()
    print(f"h 2^-{e}: largest difference {d:.2e}")
