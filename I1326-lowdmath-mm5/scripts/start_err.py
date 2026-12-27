"""the start at a solved D from other states against the solved state there, by harmonic: old rule (one polynomial for all) and new (each harmonic from the states that have it)"""
import sys; sys.path.insert(0, "tool5"); import numpy as np, mpmath as mp, log_chain as ch, log_colloc as lc
from log_colloc import DD, dd
def predict2(s, paths, margin, own=True, top=99):
    mp.mp.dps = 50; Q = [np.load(p) for p in paths]; X = [lc.var(q["D"]) for q in Q]; x = lc.var(s.D); w = lc.weights(X, x); u = float(s.u0) * float(np.exp(sum(float(a) * np.log(lc.scale(q)) for a, q in zip(w, Q))))
    u0, S, U = s.radii; c, e = mp.mpf(s.cut if len(s.deg) > 1 else "0.5"), mp.mpf(s.uend); sc = mp.log1p(c / u0); xs = []; gam = []
    for p, q in zip(paths, Q):
        name = f"{u / lc.scale(q):.6g}"; v = mp.mpf(name); f, g = mp.log1p(c / v) / sc, mp.log1p(e / v) / S; b = (g - f) / (S - sc); at = [v * mp.expm1(l * (f + b * (l - sc))) for l in (mp.log1p(a / u0) for a in U)]
        t = type(s)(str(q["D"]), s.M, s.degrees, s.uend, name, s.bend, cut=s.cut, points=at); xs.append(lc.start(t, p)); gam.append(t.gam)
    K = [(int(q["M"]) + 1) // 2 for q in Q]; W = np.zeros((s.K + 1, len(Q)))
    for k in range(s.K + 1):
        have = [i for i in range(len(Q)) if not own or k < K[i] - margin or K[i] == max(K)][:top]
        for i, a in zip(have, lc.weights([X[i] for i in have], x)): W[k, i] = float(a)
    y = z = l = 0; ww = 0
    for i, xi in enumerate(xs):
        a, b, c1, d = (v.h for v in s.unpack(xi)); f = np.repeat(W[:s.K, i], 2)[:, None]; y = y + f * a; z = z + f * b; l = l + np.r_[W[0, i], np.repeat(W[1:, i], 2)] * c1; ww = ww + W[0, i] * d[0]
    return y, z, l, ww, W
ref = sys.argv[1]; paths = sys.argv[2].split(","); q = np.load(ref); s, x = lc.load(ref, ch.Pieces); Y, Z, L, w = (v.h for v in s.unpack(x)); lab = [str(np.load(p)["D"]) + ":" + str(int(np.load(p)["M"])) for p in paths]
def show(name, r):
    y, z, l, ww, W = r; e = np.maximum(np.abs(y - Y).max(1), np.abs(z - Z).max(1)); e = e.reshape(-1, 2).max(1); j = [0, 1, 3, 6, 10, 15, 20, 25, 30, 35, 37, 40, 43, 47, 51, 54]
    print(f"{name}: largest error {e.max():.1e}; w {ww - w[0]:+.1e}; by harmonic", *(f"{2 * k + 1}:{e[k]:.0e}" for k in j if k < len(e)), "| ln h", f"{np.abs(l - L).max():.0e}")
print("reference", s.D, s.M, "fields' size", f"{np.abs(Y).max():.2f} {np.abs(Z).max():.2f}", "from", *lab)
r = predict2(s, paths, 0, False); print("weights", *(f"{v:+.1f}" for v in r[4][0])); show("one polynomial", r)
for m in (0, 4, 8): show(f"own harmonics, margin {2 * m}", predict2(s, paths, m))
for n in (3, 4, 5): show(f"own harmonics, margin 8, {n} states", predict2(s, paths[:n], 4)); show(f"one polynomial, {n} states", predict2(s, paths[:n], 0, False))
