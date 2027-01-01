import sys, os
W = os.path.expanduser("~/Worktrees/choptuik-large-d/count/solver/newmath"); sys.path.insert(0, W if os.path.isdir(W) else os.path.expanduser("~/Source/choptuik-1326count/solver/newmath"))
import why_count as y, numpy as np, time
y.flint(900)
from flint import acb, arb
a, w = arb((0.980796251 + 1.004139309) / 2), arb((5.696280408 + 6.016550669) / 2); q = (a * w) ** 2 / 2
for K in (100, 150, 200):
  b, _ = y.background(a, acb(0, w), K); X = y.weak(b, acb(0.5), K), y.weak(b, acb(2, 5), K)
  for p in (1, 5, 9, 13):
    print(K, p, [f"{float(abs(y.limit(x, q, z, K, p) / y.scale(1, 0, 0) )):.10e}" for x, z in zip(X, (0.5, acb(2, 5)))], flush=True)
K = 150; b, _ = y.background(a, acb(0, w), K); Y = 3 * float(w) + 8; XX = float(q) / 2 + 4; t = time.time()
print("count", y.growing(b, q, K, 0.0, XX, Y), time.time() - t)
