import sys, os, time; sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-lowd-math/solver/inner_conv") if len(sys.argv) < 2 else sys.path.insert(0, sys.argv[1]); import numpy as np, multidouble as md, log_colloc as lc
g = np.random.default_rng(0); n = 200000; a = [g.normal(size=n) * 2.0 ** (-53 * k) for k in range(4)]; b = [g.normal(size=n) * 2.0 ** (-53 * k) for k in range(4)]
for op, name in ((0, "add"), (1, "mul")):
    t = time.time(); [md.qd_op(op, *a, *b) for _ in range(20)]; print(f"qd_op {name}: {(time.time() - t) / 20 / n * 1e9:.1f} ns an element, one thread")
for op, name in ((0, "add"), (1, "mul")):
    t = time.time(); [md.dd_op(op, *a[:2], *b[:2]) for _ in range(20)]; print(f"dd_op {name}: {(time.time() - t) / 20 / n * 1e9:.1f} ns")
Q = lambda *s: lc.QD(*(g.normal(size=s) * 2.0 ** (-53 * k) for k in range(4)))
A, B = Q(146, 74), Q(74, 5000); t = time.time(); A @ B; t = time.time() - t; print(f"QD (146 x 74)(74 x 5000): {t:.2f} s, {t / (146 * 74 * 5000) * 1e9:.1f} ns a multiply-add on {lc.POOL._max_workers} threads")
M = Q(180, 180); t = time.time(); md.qd_solve(*M.p, *Q(180).p); print(f"qd_solve 180: {time.time() - t:.2f} s")
