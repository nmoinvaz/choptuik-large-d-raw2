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



import cone_rows
km = cone_rows.class_weights(20000, 0.215, EM)
_j = np.arange(20000.0)
sh_all = np.exp((EA - 0.215) * _j) * (1 + np.exp(-2 * EA * _j)) / (1 + np.exp(-2 * 0.215 * _j))
mut = "--mutate=power" in sys.argv
pw = 2.0 if mut else 1.0

def band(R, lo, hi):
    """l2 bound of the rows over degrees lo..hi-1 of a boundary-value matrix (R: points x N), one component"""
    return np.sqrt((np.abs(R[:, lo:hi] * (sh_all * km)[lo:hi]) ** 2).sum(1))

def extrap(R, lo, hi, j0, j1):
    """l2 bound over degrees j0..j1-1 when the entries of R follow |R_sj| = rho_s (ref / j)^pw with rho_s fitted on lo..hi-1"""
    jj = np.arange(lo, hi)
    rho = np.sqrt((np.abs(R[:, lo:hi] * sh_all[lo:hi]) ** 2 * (jj / 1.0) ** (2 * pw)).mean(1))
    J = np.arange(j0, j1)
    return rho * np.sqrt((km[j0:j1] ** 2 * J.astype(float) ** (-2 * pw)).sum())

print("g: l2 bound of V over degrees 300..539 (matrix), 551.. (extrapolated, entries times j^pw fitted on 480..539); test: 500..539 predicted from 300..399 against the matrix", flush=True)
bad = 0
for g in (int(a) for a in sys.argv[1:] if not a.startswith("--")):
    t0 = time.time()
    Mv = tg.window(g * wg, (g + 1) * wg, 4) - window_T(g, 4)
    res_ = {}
    for name, rows in (("q", slice(0, N)), ("W", slice(N, 2 * N))):
        R = V[EM] @ (Mv[rows] / cha[:, None])
        comp = []
        for k in (0, 1):
            Rk = R[:, k * N:(k + 1) * N]
            comp.append((band(Rk, 300, 540), extrap(Rk, 480, 540, 551, 20000), band(Rk, 500, 540), extrap(Rk, 300, 400, 500, 540)))
        res_[name] = comp
    mid = max(sum(c[0] for c in res_[n]).max() for n in res_)
    tail = max(sum(c[1] for c in res_[n]).max() for n in res_)
    act = max(sum(c[2] for c in res_[n]).max() for n in res_)
    pred = max(sum(c[3] for c in res_[n]).max() for n in res_)
    ok = pred >= 0.8 * act
    bad += not ok
    print(f"g {g:3d}: r_band(300..539) {mid:.3e}  r_tail(551..) {tail:.3e}  test: 500..539 matrix {act:.3e} predicted {pred:.3e} {'ok' if ok else 'PREDICTION TOO LOW'}  ({time.time() - t0:.0f} s)", flush=True)
sys.exit(1 if bad else 0)
