"""One group's map split into transport (pointwise terms, the triangular weight) and integral terms.
usage: vsplit.py g [g ...]"""
import sys, time, numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt")
exec(open("/home/nathan/Source/out-exmat/r8/supgrowth.py").read().split("def inputs")[0])
cv = np.polynomial.chebyshev.chebval
C = tg.C
n1 = C.n1
T_end = tg.T
wg = tg.T / G

def fields(x):
    f = {k: v.v for k, v in C.cone_funcs(x[:n1], x[n1:]).items()}
    W, Psi, ch, c, chi, be, Z = (f[k] for k in ("W", "Psi", "chat", "c", "chi", "beta", "Z"))
    c1 = 1 + c
    kap = W - 2 * ch
    chih = C.A0 @ (kap * chi)
    bh = C.A1 @ (chih - 2 * be * ch)
    return bh, Z * c1

class TLoc(type(tg)):
    pass

def loc_matrix(self, x):
    bh, zc = fields(x)
    def m(v):
        co = self.Cm @ v
        co[np.abs(co) < self.cut * max(np.abs(co).max(), 1.0)] = 0.0
        return self.b.mult(co)
    N = self.b.N
    Lm = np.zeros((2 * N, 2 * N))
    Lm[:N, :N] = m(bh)
    Lm[:N, N:] = -m(zc)
    return Lm

def window_T(g, steps=4):
    TLoc.DN = loc_matrix
    tl = object.__new__(TLoc)
    tl.__dict__.update(tg.__dict__)
    return tl.window(g * wg, (g + 1) * wg, steps)

def hp_data(e, rng):
    out = []
    for j in (400, 450, 500, 550):
        for k in (0, 1):
            a = np.zeros(2 * N); a[k * N + j] = cha[j] / np.cosh(j * e); out.append(a)
    for r in range(8):
        a = np.zeros(2 * N)
        for k in (0, 1):
            c = np.zeros(N); c[300:] = rng.standard_normal(N - 300) * np.exp(-rng.uniform(0, 0.02) * jn[300:])
            a[k * N:(k + 1) * N] = c * cha
        a /= sup(a, e)
        out.append(a)
    return out

def eta_of(z):
    x = (z - tg.b.sc) / tg.b.h
    return np.log(np.abs(x + np.sqrt(x - 1) * np.sqrt(x + 1))).min() if False else np.log(np.abs(x + np.sqrt(x + 1) * np.sqrt(x - 1)))

def weight(g, K=5, full=False):
    """sup over the boundary of E_eta_m of the larger row sum of the triangular weight; and max eta of y_tau(E_eta_m)"""
    th = np.linspace(0, 2 * np.pi, 4000, endpoint=False)
    s = tg.b.sc + tg.b.h * np.cosh(EM + 1j * th)
    tau = wg
    us = (np.arange(K) + 0.5) / K * tau
    du = tau / K
    # bh, zc at the K time nodes, Chebyshev coefficients
    cb, cz = [], []
    for u in us:
        x = tg.data(g * wg + u)
        bh, zc = fields(x)
        cb.append(tg.Cm @ bh); cz.append(tg.Cm @ zc)
    def pos(r):
        return 1 - (1 - s) * np.exp(-r)
    # position at time u of the path that arrives at s at time tau: pos(tau - u)
    B = np.array([cv((pos(tau - u) - tg.b.sc) / tg.b.h, c) for u, c in zip(us, cb)])   # K x S
    Zc = np.array([cv((pos(tau - u) - tg.b.sc) / tg.b.h, c) for u, c in zip(us, cz)])
    e = B - 1.0
    cum_after = np.cumsum((e * du)[::-1], axis=0)[::-1] - 0.5 * e * du      # integral from u_k to tau (midpoint rule)
    wqq = np.exp(cum_after[0] + 0.5 * e[0] * du)                          # whole interval
    wqw = np.zeros(len(s))
    for k, u in enumerate(us):
        wqw += np.abs(np.exp(cum_after[k])) * np.abs(Zc[k]) * np.exp(-u) * du
    wWW = np.exp(-tau)
    row_q = np.abs(wqq) + wqw
    if full:
        return max(row_q.max(), wWW), np.abs(wqq).max(), wqw.max(), eta_of(pos(tau)).max(), wqq
    return max(row_q.max(), wWW), np.abs(wqq).max(), wqw.max(), eta_of(pos(tau)).max()



g0, A = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(11)
X = hp_data(EM, rng)
Ms = [window_T(g0 + i, 4) for i in range(A)]
def part(x, lo, hi):
    y = x.copy() / np.tile(cha, 2)
    y = y.reshape(2, N); z = np.zeros_like(y); z[:, lo:hi] = y[:, lo:hi]
    return max(np.abs(V[EM] @ z[k]).max() for k in (0, 1))
print("a, max over the test inputs of: sup of the carried function, its part of degree < 300, its part of degree < 100", flush=True)
cur = list(X)
for a in range(1, A + 1):
    cur = [Ms[a - 1] @ x for x in cur]
    print(f"a {a:2d}: sup {max(sup(x, EM) for x in cur):.4f}  low(<300) {max(part(x, 0, 300) for x in cur):.3e}  low(<100) {max(part(x, 0, 100) for x in cur):.3e}", flush=True)
