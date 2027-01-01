from cssD import *
def signs(B, K, x0=0.03, x1=5.0, N=100):
    g = np.linspace(x0, x1, N); v = [B.late(x, K).real for x in g]; out = []
    for a, b, p, q in zip(g, g[1:], v, v[1:]):
        if float((p / q)) < 0:
            s = p
            for _ in range(22):
                m = (a + b) / 2; w = B.late(m, K).real
                a, b = (m, b) if float(w / s) > 0 else (a, m)
            out.append(round(a, 5))
    return out
for D, j in ((12, 0), (12, 1), (12, 2), (4, 0), (4, 1), (4, 2)):
    n = D - 2; R = ne.roots(n, 120, j + 1, top=math.sqrt(n) - 0.01); r = R[j]; B = Back(n, r, 200)
    print(D, j, round(float(r), 6), "r^2/n", round(float(r * r / n), 4), *[(K, signs(B, K)) for K in (100, 200)], flush=True)
