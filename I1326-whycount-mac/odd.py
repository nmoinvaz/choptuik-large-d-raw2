import sys, os
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326count/solver/newmath"))
import why_count as y, numpy as np
y.flint(900)
from flint import acb, arb
a, w = arb((0.980796251 + 1.004139309) / 2), arb((5.696280408 + 6.016550669) / 2); q = (a * w) ** 2 / 2
for K in (100, 150, 200, 300, 450):
    b, _ = y.background(a, acb(0, w), K); Y = 3 * float(w) + 8; X = float(q) / 2 + 4
    f = lambda z: y.miss(b, q, z, K)
    N = [y.turns(f, [x0 - 1j * Y, x1 - 1j * Y, x1 + 1j * Y, x0 + 1j * Y], 60, 0.6) for x0, x1 in ((0.0, X), (0.0, 0.3), (0.3, X))]
    g = np.linspace(0.02, X, 60); v = [f(x).real for x in g]
    print(K, [round(n, 3) for n in N], "real zeros near", [round((g[i] + g[i + 1]) / 2, 2) for i in range(59) if float(v[i] / v[i + 1]) < 0], "converge", [f"{float(abs(f(z))):.4e}" for z in (0.5, 2 + 5j)], flush=True)
