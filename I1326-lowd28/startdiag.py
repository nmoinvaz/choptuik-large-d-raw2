"""startdiag.py TARGET STATE,STATE,... [ORDER,ORDER,...]: the start of a solve predicted from the states, against the stored state TARGET on its own grid.
With TARGET = D:M:N:UEND:U0:BEND:CUT there is no known answer: the orders are compared with each other and with the residual"""
import sys, time, numpy as np
import log_chain as ch, log_colloc as lc
tgt, paths = sys.argv[1], sys.argv[2].split(","); known = tgt.endswith(".npz"); var = lambda p: float(lc.var(np.load(p)["D"]))
if known:
    t, x = lc.load(tgt, ch.Pieces); D = str(np.load(tgt)["D"]); s = t
else:
    D, M, N, ue, u0, bend, cut = tgt.split(":"); near = float(lc.near_scale(D, M, ue, paths[:6]))
    s = ch.Pieces(D, int(M), N, ue, f"{0.0 + float(u0):.6g}", bend, cut=cut); s.bends([0.0])
def parts(v): y, z, l, w = s.unpack(v); return y.h, z.h, l.h, w.h
def show(name, a, b):
    y, z, l, w = (p - q for p, q in zip(parts(a), parts(b))); Y, Z, L, W = parts(b); n = 2 * s.K; o = s.parts[-1][0]
    k = np.abs(y).max(1); i = int(np.argmax(k)); j = int(np.argmax(np.abs(y[i]))); U = float(s.radii[2][j])
    print(f"{name}: y {np.abs(y).max():.1e} of {np.abs(Y).max():.1e} (harmonic part {i}, U {U:.4g}), z {np.abs(z).max():.1e} of {np.abs(Z).max():.1e}, cone {np.abs(l).max():.1e} of {np.abs(L).max():.1e}, w {W[0] - 0:.9f} off {w[0]:+.1e}; inside {np.abs(y[:, :o]).max():.1e} at the cone {np.abs(y[:, o:]).max():.1e}", flush=True)
def res(name, v):
    try: s.join(v); r = s.res(v).h; nf = s.nf; print(f"   {name}: residual {np.abs(r[:nf]).max():.1e} in the field, {np.abs(r[nf:-1]).max():.1e} at the cone, phase {abs(r[-1]):.1e}", flush=True)
    except Exception as e: print("   no residual:", type(e).__name__, str(e)[:120], flush=True)
order = sorted(paths, key=lambda p: abs(var(p) - float(lc.var(D)))); prev = None
print("to D", D, "from", [str(np.load(p)["D"]) for p in order], "sum |w|", [round(sum(abs(float(v)) for v in lc.weights([lc.var(np.load(p)["D"]) for p in order[:k]], lc.var(D))), 1) for k in range(2, len(order) + 1)])
for k in map(int, sys.argv[3].split(",")) if len(sys.argv) > 3 else range(3, len(order) + 1):
    b = time.time(); v = lc.predict(s, order[:k]); 
    if known: show(f"{k} states against the stored one", v, x)
    if prev is not None: show(f"{k} states against {pk}", v, prev)
    res(f"{k} states ({time.time() - b:.0f} s)", v); prev, pk = v, k
if known: res("the stored state", x)
