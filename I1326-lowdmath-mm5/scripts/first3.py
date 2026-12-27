import sys, time, io, contextlib, os
sys.path.insert(0, "tool4"); import numpy as np, log_colloc as lc, log_chain as ch
from log_colloc import DD
Q = "st/t4_D10_M57_N96_1.3_0.0413_n1.npz st/t4_D8.5_M65_N116_1.3_0.0206_n1.npz st/t4_D8_M65_N124_1.3_0.0153_n1.npz st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz".split()
def one(spec, M=49): s = ch.Pieces("7.2426", M, spec, "1.3", "0.00886", "n1", cut="0.4"); x = lc.predict(s, Q); s.join(x); f, J = s.res(x, True); return s, x, f, J
def step(s, f, J):
    with contextlib.redirect_stdout(io.StringIO()): return s.factors(J, 2 * s.K + 30).solve(-f)
s1, x1, f1, J1 = one("132"); d1 = x1
s2, x2, f2, J2 = one("3x28+52"); q = np.load("w1.npz")
# the one-piece step as a "state": interpolate on U (same u0, uend, shape), not through start()
def carry(s1, s2, d):
    y, z, l, w = s1.unpack(d); X = s2.radii[2]; import mpmath as mp
    t = np.array([float(mp.log1p(u / mp.mpf(s1.u0)) / s1.radii[1]) for u in X]) * 2 - 1; A = s1.A[0]; out = []
    T = DD(np.array([[float(mp.cos(k * mp.acos(2 * mp.log1p(u / mp.mpf(s1.u0)) / s1.radii[1] - 1).real)) for k in range(s1.N + 1)] for u in X]))
    return s2.pack((y @ A.T) @ T.T, (z @ A.T) @ T.T, l, w)
xc = carry(s1, s2, x1); print("starts differ by", f"{(xc - x2).max():.1e}")
e = carry(s1, s2, d1); r = (J2 @ e[:, None])[:, 0] + f2; b = np.abs(r[:s2.nf].h.reshape(2, 2 * s2.K, s2.N + 1)); print("defect of the one-piece step, largest", f"{b.max():.1e}", "cone", f"{np.abs(r.h[s2.nf:]).max():.1e}")
for i in (0, 1): print("YZ"[i], "points with the largest:", [(int(p), f"{b[i][:, p].max():.0e}") for p in np.argsort(-b[i].max(0))[:8]])
v = np.abs((xc - x2).h[:s2.nf]).reshape(2, 2 * s2.K, -1); print("start difference by point Y", " ".join(f"{a:.0e}" for a in v[0].max(0)[::6])); print("by harmonic part Y", " ".join(f"{a:.0e}" for a in v[0].max(1)[:12])); print("l, w", np.abs((xc - x2).h[s2.nf:]).max(), "gam", np.abs(s1.gam - s2.gam).max())
print("radii", [str(a)[:20] for a in s1.radii[:2]], [str(a)[:20] for a in s2.radii[:2]], "T check", f"{(carry(s1, s1, x1) - x1).max():.0e}")
for p in Q:
    D = str(np.load(p)["D"]); a, b = (ch.Pieces(D, 49, n, "1.3", "0.01", "n1", cut="0.4") for n in ("132", "3x28+52")); u, w = lc.start(a, p), lc.start(b, p); print(D, f"start of the seed on both grids differs by {(carry(a, b, u) - w).max():.1e}, gam {np.abs(a.gam - b.gam).max():.0e}", flush=True)
