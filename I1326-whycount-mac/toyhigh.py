import sys, os, math, numpy as np
sys.path.insert(0, os.path.expanduser("~/Source/out-count/solver/newmath"))
import why_count as y
y.flint(700)
from flint import acb, arb
S = [(0.709805376, 3.978969507), (0.839607073, 4.512481007), (0.906924202, 4.957568549), (0.950064965, 5.346576611), (0.980796251, 5.696280408), (1.004139309, 6.016550669)]
def solve(a, w, K):
    a, w, h = arb(a), arb(w), arb(1e-25); a0, w0 = a, w
    for _ in range(60):
        f = y.own(a, w, K); fa, fw = (y.own(a + h, w, K) - f) / h, (y.own(a, w + h, K) - f) / h; det = fa.real * fw.imag - fa.imag * fw.real
        da, dw = (f.imag * fw.real - f.real * fw.imag) / det, (fa.imag * f.real - fa.real * f.imag) / det; s = max(abs(float(da)), abs(float(dw))); t = min(1, 0.02 / s)
        a, w = (a + da * t).mid(), (w + dw * t).mid()
        if s < 1e-20: return a, w, float(det / abs(fa) / abs(fw))
    return None
low = None
for m in range(1, 16):
    K = 130 + 12 * m
    if m < len(S): g = S[m]
    else: g = tuple(3 * S[-1][i] - 3 * S[-2][i] + S[-3][i] for i in (0, 1))
    r = solve(*g, K)
    if r is None: print(m, "no solution from", g); break
    a, w, o = r
    if m >= len(S): S.append((float(a), float(w)))
    q = (a * w) ** 2 / 2; b, _ = y.background(a, acb(0, w), K); z = 0.15 + 1j * (float(w) + 1.1) if low is None else low + 1j * (float(w) - wl)
    for _ in range(40):
        h = 1e-9; v = complex(y.miss(b, q, z, K)); u = complex(y.miss(b, q, z + h, K)); d = v * h / (u - v); d *= min(1, .1 / abs(d)); z -= d
        if abs(d) < 1e-11: break
    low, wl = z, float(w)
    N = y.turns(lambda t: y.miss(b, q, t, K), [0.004 - 1j * (3 * float(w) + 8), float(q) / 2 + 4 - 1j * (3 * float(w) + 8), float(q) / 2 + 4 + 1j * (3 * float(w) + 8), 0.004 + 1j * (3 * float(w) + 8)], 120, 0.6)
    print(f"m {m} a {float(a):.8f} w {float(w):.8f} orientation {o:+.3f} lowest zero {z.real:+.6f} {z.imag:+.6f}i step {abs(d):.0e}  count {N:.4f}", flush=True)
