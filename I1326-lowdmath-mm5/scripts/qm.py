import time, numpy as np, multidouble as md; print(md.__file__)
g = np.random.default_rng(1); r = lambda *s: [np.ascontiguousarray(g.normal(size=s) * 2.0 ** (-53 * i)) for i in range(4)]
import inspect; print((md.qd_matmul.__doc__ or "")[:900])
for n, m, k in ((114, 116, 1), (114, 116, 50), (146, 74, 512), (112, 512, 50), (112, 513, 50), (112, 4000, 50), (4000, 50, 1), (4000,170,50), (8,8,8), (1, 65, 500)):
    a, b = r(n, m), r(m, k); t = time.time(); [md.qd_matmul(*a, *b) for _ in range(3)]; t = time.time() - t; print(n, m, k, f"{t / 3 / (n * m * k) * 1e9:.1f} ns")
