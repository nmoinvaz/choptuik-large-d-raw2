"""a random case through dd_matmul, dd_op, qd_op and QDLu: a hash of every result and the time"""
import hashlib, time, sys, numpy as np, multidouble as md
g = np.random.default_rng(7); r = lambda *s, k=2: [np.ascontiguousarray(g.normal(size=s) * 2.0 ** (-53 * i)) for i in range(k)]; print(md.__file__, md.isa() if callable(getattr(md, "isa", None)) else "")
def run(name, f, per, reps=3):
    b = 1e9
    for _ in range(reps): t = time.time(); q = f(); b = min(b, time.time() - t)
    print(f"{name}: {hashlib.sha256(b''.join(np.ascontiguousarray(v).tobytes() for v in q)).hexdigest()[:16]}  {b / per * 1e9:.2f} ns", flush=True)
for n, m, k in ((60, 50, 40), (300, 300, 300), (146, 74, 2000)): a, b = r(n, m), r(m, k); run(f"dd_matmul {n} x {m} x {k}", lambda: md.dd_matmul(*a, *b), n * m * k)
a, b = r(200000), r(200000)
for i, o in enumerate(("add", "mul", "div", "sub")): run(f"dd_op {o}", lambda: md.dd_op(i, *a, *b), 200000)
a, b = r(50000, k=4), r(50000, k=4)
for i, o in enumerate(("add", "mul", "div", "sub")): run(f"qd_op {o}", lambda: md.qd_op(i, *a, *b), 50000)
A, b = r(150, 150, k=4), r(150, 5, k=4); f = md.QDLu(*A); run("QDLu solve 150, 5 columns", lambda: md.QDLu(*A).solve(*b), 150 ** 3 / 3); run("  its transpose", lambda: f.solve(*b, transpose=True), 150 ** 2 * 5)
A, b = r(150, 150), r(150); run("dd_solve 150", lambda: [np.asarray(v) for v in md.dd_solve(*A, *b)[:2]], 150 ** 3 / 3)
