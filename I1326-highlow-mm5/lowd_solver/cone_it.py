import sys, numpy as np
sys.path.insert(0, "/Users/nathan/Source/out-highlow/tool")
import log_colloc as lc, log_chain as ch
from log_colloc import mp
D, M, N, uend, u0, bend, cut, path = sys.argv[1:9]
s = ch.Pieces(D, int(M), N, uend, u0, bend, cut=cut)
x = lc.start(s, path)
a, w, Y, Z = lc.series(path); k = min(2 * s.K, Y.shape[1]); B = s.B[:, :k]
def make(l):
    h = lc.exp(s.C @ l); h0 = lc.exp(l[:1, 0]); u = (h0 * s.a0 + h * s.a1) * s.u; v = u / (u + s.num([mp.mpf(a)])); out = []
    for F in (Y, Z):
        q = s.arr(np.zeros(v.shape)); C = (F if s.arr is lc.DD else lc.quad(F))[:, :k] @ B.T
        for j in range(F.shape[0] - 1, -1, -1): q = q * v + C[j][:, None]
        out.append(s.P @ q)
    return out
l = x[s.nf:s.size].reshape(-1, 1)
for it in range(int(sys.argv[9])):
    y, z = make(l); X = s.pack(y, z, l[:, 0], w); s.join(X); f = s.res(X)
    R = f.h[:s.nf]; r = f.h[s.nf:s.size]
    print(it, "residual: fields", np.abs(R).max(), "cone", np.abs(r).max(), "Delta", float(2 * np.pi / X.h[-1]), flush=True)
    yy, zz, ll, ww = s.unpack(X); g = s.fields(yy, zz, ll)[10]; c1 = lc.exp(g @ s.at1.T); xh = lc.exp((s.C @ l + lc.ln(s.nd)) * 0.5); q = (c1 / xh).h
    A = s.PC.h @ (-0.5 * q * s.C.h + 0.5 * X.h[-1] * s.Ct.h)
    l = l - lc.DD(np.linalg.solve(A, r)[:, None]) if s.arr is lc.DD else l - lc.quad(lc.DD(np.linalg.solve(A, r)[:, None]))
if len(sys.argv) > 10:
    y, z = make(l); X = s.pack(y, z, l[:, 0], w); s.save(sys.argv[10], X); print("saved", sys.argv[10])
