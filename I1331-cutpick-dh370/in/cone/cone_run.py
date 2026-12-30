"""cone_run.py: the null-cone collapse at D = n + 2 on one polynomial grid x = r/s(u) in [0, 1], tuned in one strength; the edge s(u) follows (1 + d) times the past light cone of the end point.
F(tau, x) = phi: F_tau = s phid + (w - b x) F_x, ds/du = -b, dtau = du/s;  delta = -2 int r phi_r^2, w = (n - 1)/2 int_0^1 t^(n - 2) e(x t) dt with e = exp(-delta), g = 2 w/e,
s phid = (n/2) int_0^1 t^(n/2 - 1) (w F_x)(x t) dt.  Needs b >= w(1): the edge then moves in at least as fast as light, and no condition is set there.
The cone r_c(u) is traced backward from the last crossing of an earlier run; backward every ray runs into it, so its start does not matter.  b = (1 + d) w(r_c) + ln(s/((1 + d) r_c)).

    cone_run.py BASE LO HI [--J=80 --d=.05 --low=.052 --high=.1 --procs=3 --q=0.30283 --stages=4 --c=.25 --amp=0]     q = exp(-Delta/2) of the solution expected at the end
A run's side is the first peak of 1 - g outside [low, high] after the swings the data's own solution fills: above +1, below -1; a run that ends in between has side 0."""
import sys, time, numpy as np
from concurrent.futures import ProcessPoolExecutor
KW = dict(v[2:].split("=", 1) for v in sys.argv[1:] if v.startswith("--") and "=" in v); A = [v for v in sys.argv[1:] if not v.startswith("--")]
J, W, STAGES = int(KW.get("J", 80)), int(KW.get("procs", 3)), int(KW.get("stages", 4)); d, low, high, q, c, amp = (float(KW.get(k, v)) for k, v in (("d", .05), ("low", .052), ("high", .1), ("q", .30283), ("c", .25), ("amp", 0)))
def bary(x, w, t):
    D = t[:, None] - x[None, :]; hit = np.abs(D) < 1e-300; D[hit] = 1; Q = w / D; L = Q / Q.sum(1, keepdims=True); r = hit.any(1); L[r] = hit[r]; return L
class Grid:
    def __init__(s, J, n):
        s.J, s.n = J, n; k = np.arange(J + 1); s.x = X = np.sin(np.pi * k / (2 * J)) ** 2; s.w = (-1.0) ** k; s.w[[0, -1]] *= .5; D = np.zeros((J + 1, J + 1))
        for i in range(J + 1):
            for j in range(J + 1):
                if i != j: D[i, j] = s.w[j] / s.w[i] / np.sin(np.pi * (i - j) / (2 * J)) / np.sin(np.pi * (i + j) / (2 * J))
            D[i, i] = -D[i].sum()
        s.D = D; t, p = np.polynomial.legendre.leggauss(J + 12); t, p = (t + 1) / 2, p / 2
        def mean(m): return np.array([(p * t ** m) @ bary(X, s.w, X[i] * t) for i in range(J + 1)])
        s.A1, s.Aw, s.Ap = mean(1), mean(n - 2), mean(n // 2 - 1)
    def eval(s, F):
        Fx = s.D @ F; e = np.exp(2 * s.x ** 2 * (s.A1 @ Fx ** 2)); w = (s.n - 1) / 2 * (s.Aw @ e); return Fx, w, 2 * w / e, s.n / 2 * (s.Ap @ (w * Fx))
G = Grid(J, 10); BASE = np.loadtxt(A[0], comments="#").T; R1 = float(next(l for l in open(A[0]) if l.startswith("# R1")).split()[2])
def at(v, t):
    r = BASE[0]; out = np.empty(len(t))
    for i, y in enumerate(t):
        a = min(max(np.searchsorted(r, y) - 6, 0), len(r) - 12); X = r[a:a + 12]; L = np.array([np.prod([(y - X[m]) / (X[j] - X[m]) for m in range(12) if m != j]) for j in range(12)]); out[i] = L @ v[a:a + 12]
    return out
def run(p, cone=None, end=30, keep=False):
    """cone = (u, ln r_c, u*) of an earlier run, or None: the edge is then the light ray from R1"""
    m = 1 + d if cone else 1.0; s = R1 * m if not cone else m * np.exp(cone[1][0]); F = at(BASE[1], s * G.x) + p * at(BASE[2], s * G.x)
    if amp: F = F + amp * np.random.default_rng(int(abs(p) * 1e18) % 2 ** 32).standard_normal(J + 1) * np.abs(F).max()
    row = bary(G.x, G.w, np.array([1 / m]))[0]; inner = G.x <= 1 / m + 1e-9; u = 0.0; last = None; zs, pk, peak, hist, slack = [], [], 0.0, [], 9.0; n = 0; dt = c * np.diff(G.x).min() * 4
    def target(u): return np.interp(u, cone[0], cone[1]) if u <= cone[0][-1] else cone[1][-1] + np.log((cone[2] - u) / (cone[2] - cone[0][-1]))
    def rhs(F, s, u):
        Fx, w, g, ph = G.eval(F); b = m * (row @ w) + (np.log(s / m) - target(u) if cone else 0.0); return ph + (w - b * G.x) * Fx, -b * s, w, g, b, Fx[0]
    with np.errstate(all="ignore"):
        while True:
            if cone and u >= cone[2]: why = "past u*"; break
            k1, s1, w, g, b, cen = rhs(F, s, u); o = (1 - g)[inner].max(); cen = cen / s; slack = min(slack, b - w[-1])
            if last and (cen < 0) != (last[1] < 0): zs.append(last[0] + (u - last[0]) * last[1] / (last[1] - cen)); pk.append(peak); peak = 0.0
            peak = max(peak, o); last = (u, cen)
            if keep and n % 4 == 0: hist.append((u, s, w))
            if not o <= .4: pk.append(peak); why = "collapse" if o > .4 else "nan"; break
            if len(zs) >= end: why = "end"; break
            if len(zs) > 1 and pk[-1] < .02: why = "fade"; break
            if n > 300000: why = "steps"; break
            k2, s2, *_ = rhs(F + dt / 2 * k1, s + dt / 2 * s1, u); k3, s3, *_ = rhs(F + dt / 2 * k2, s + dt / 2 * s2, u); k4, s4, *_ = rhs(F + dt * k3, s + dt * s3, u)
            u += dt / 6 * (s + 4 * (s + dt / 2 * s1) + (s + dt * s3)); F = F + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); s = s + dt / 6 * (s1 + 2 * s2 + 2 * s3 + s4); n += 1
    gaps = np.diff(zs); return dict(why=why, pk=pk[1:] if len(pk) > 1 else pk, per=[2 * np.log(x / y) for x, y in zip(gaps, gaps[1:])], zs=zs, slack=slack, hist=hist, n=n)
def trace(h, ulast, us):
    """the past light cone of (u*, 0) along the history h, from u = ulast back to 0"""
    h = [x for x in h if x[0] <= ulast]; U = np.array([x[0] for x in h]); rc = np.empty(len(h)); s = h[-1][1]; r = min(.8 * s, (us - ulast) * float(np.interp(.8, G.x, h[-1][2]))); rc[-1] = r
    speed = lambda i, r: float(bary(G.x, G.w, np.array([min(r / h[i][1], 1.0)]))[0] @ h[i][2])
    for i in range(len(h) - 1, 0, -1):
        du = U[i] - U[i - 1]; a = speed(i, r); r1 = r + du * a; r = r + du / 2 * (a + speed(i - 1, r1)); rc[i - 1] = r
    return U, np.log(rc), us
def job(v): return v[0], run(*v[1:])
def side(r):
    for i, x in enumerate(r["pk"]):
        if not low <= x <= high: return 1 if x > high else -1
    return 0
def say(r): return f"{r['why']}, {len(r['pk'])} peaks, b - w(1) >= {r['slack']:.3f} | echo " + " ".join(f"{x:.4f}" for x in r["per"]) + " | peaks " + " ".join(f"{x:.5f}" for x in r["pk"])
def pair(ex, a, b, cone): return [r for _, r in ex.map(job, [(0, a, cone, 30, True), (1, b, cone, 30, True)])]
def bisect(ex, lo, hi, sl, cone, tol):
    while hi - lo > tol:
        ps = [lo + (hi - lo) * (i + 1) / (W + 1) for i in range(W)]; ss = [side(r) for _, r in ex.map(job, [(i, p, cone) for i, p in enumerate(ps)])]; k = next((i for i, x in enumerate(ss) if x != sl), W); old = hi - lo; lo, hi = (ps[k - 1] if k else lo), (ps[k] if k < W else hi)
        if hi - lo >= old: break
    return lo, hi
if __name__ == "__main__":
    t0 = time.time(); lo, hi = float(A[1]), float(A[2]); cone = None
    with ProcessPoolExecutor(W) as ex:
        L, H = pair(ex, lo, hi, None)
        if side(L) * side(H) != -1: sys.exit(f"no change of side: {say(L)}; {say(H)}")
        for n in range(1, STAGES + 1):
            lo, hi = bisect(ex, lo, hi, side(L), cone, 1e-8 if n == 1 else 1e-11 if n == 2 else 1e-18); L, H = pair(ex, lo, hi, cone); print(f"stage {n}: p {lo!r} width {hi - lo:.1e} [{time.time() - t0:.0f} s]\n  lo {say(L)}\n  hi {say(H)}", flush=True)
            if n == STAGES: break
            z = [x for x, y in zip(L["zs"], H["zs"]) if abs(x - y) < 1e-3 * abs(x - L["zs"][0] + 1e-9)]; us = z[-1] + (z[-1] - z[-2]) * q / (1 - q); cone = trace(H["hist"], z[-1], us); m, w = (lo + hi) / 2, max(hi - lo, 1e-9 if n == 1 else 1e-12); print(f"  cone aimed at u* {us:.9f}, r_c(0)/R1 {np.exp(cone[1][0]) / R1:.6f}, {len(z)} common crossings", flush=True)
            while True:
                L, H = pair(ex, m - w, m + w, cone)
                if side(L) * side(H) == -1: lo, hi = m - w, m + w; break
                w *= 10
                if w > 1e-2: sys.exit(f"stage {n + 1}: no change of side\n  lo {say(L)}\n  hi {say(H)}")
