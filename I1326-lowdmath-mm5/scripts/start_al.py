"""the start at a solved D from other states: states turned at each radial point by an angle a(U) before the polynomial in D, float64"""
import sys; sys.path.insert(0, "tool5"); import numpy as np, mpmath as mp, log_chain as ch, log_colloc as lc
ref = sys.argv[1]; paths = sys.argv[2].split(","); s, x = lc.load(ref, ch.Pieces); Y, Z, L, w = (v.h for v in s.unpack(x)); K = s.K; h = 2 * np.arange(K) + 1
cx = lambda f: f[0::2] + 1j * f[1::2]                                              # f = Re c e^{i h th}, since f = sum re cos - im sin
mp.mp.dps = 50; Q = [np.load(p) for p in paths]; X = [lc.var(q["D"]) for q in Q]; W = np.array([float(a) for a in lc.weights(X, lc.var(s.D))]); u = float(s.u0) * float(np.exp(sum(a * np.log(lc.scale(q)) for a, q in zip(W, Q))))
u0, S, U = s.radii; c, e = mp.mpf(s.cut), mp.mpf(s.uend); sc = mp.log1p(c / u0); F = []; ll = []
for p, q in zip(paths, Q):
    name = f"{u / lc.scale(q):.6g}"; v = mp.mpf(name); f, g = mp.log1p(c / v) / sc, mp.log1p(e / v) / S; b = (g - f) / (S - sc); at = [v * mp.expm1(l * (f + b * (l - sc))) for l in (mp.log1p(a / u0) for a in U)]
    t = ch.Pieces(str(q["D"]), s.M, s.degrees, s.uend, name, s.bend, cut=s.cut, points=at); a, b, c1, d = (v.h for v in t.unpack(lc.start(t, p))); F.append((cx(a), cx(b))); ll.append((c1, d[0]))
R = cx(Y), cx(Z)
def front(c):                                                                       # where the band of harmonics K/4..K/2 of Y is largest, in theta
    G = 2048; th = np.pi * np.arange(G) / G; lo, hi = K // 4, K // 2; env = np.abs(np.exp(1j * np.outer(th, h[lo:hi])) @ c[lo:hi]); i = env.argmax(0); y0, y1, y2 = (np.take_along_axis(env, ((i + d) % G)[None], 0)[0] for d in (-1, 0, 1)); return np.unwrap(2 * (th[i] + np.pi / G * 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2))) / 2
def first(c): return -np.unwrap(np.angle(c[0]))
def anchor(a): return a - np.pi * np.round((a[:, :1] - a[:1, :1]) / np.pi)
def rep(name, y, z):
    ey, ez = np.abs(y - R[0]), np.abs(z - R[1]); e = np.maximum(ey, ez).max(1); r = np.maximum(ey, ez).max(0); n = np.linspace(0, s.N, 12).astype(int); print(f"{name}: largest {e.max():.1e}; harmonic", *(f"{h[k]}:{e[k]:.0e}" for k in (0, 1, 3, 6, 10, 15, 20, 25, 30, 40, 50) if k < K), "| along the radius", *(f"{r[i:j].max():.0e}" for i, j in zip(n, n[1:])))
turn = lambda c, a: c * np.exp(1j * np.outer(h, a))
print("weights", *(f"{v:+.1f}" for v in W))
rep("none", *(sum(a * f[j] for a, f in zip(W, F)) for j in (0, 1)))
for name, fn, comp in ("front of Y", front, 0), ("front of Z", front, 1), ("first harmonic of Y", first, 0), ("first harmonic of Z", first, 1):
    A = anchor(np.array([fn(f[comp]) for f in F])); a = W @ A; true = anchor(np.r_[A[:1], [fn(R[comp])]])[1]
    print(f"  angle, {name}: at the center, middle, end for each state", *(f"{v[0]:.3f}/{v[s.N // 2]:.3f}/{v[-1]:.3f}" for v in A), "| extrapolated minus true", f"{np.abs(a - true).max():.1e}", "jumps", f"{np.abs(np.diff(A, axis=1)).max():.2f}")
    for sign in (1, -1): rep(f"turned by the {name}, sign {sign:+d}", *(turn(sum(v * turn(f[j], sign * b) for v, f, b in zip(W, F, A)), -sign * a) for j in (0, 1)))
