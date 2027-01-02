import sys, numpy as np
exec(open("supgrowth.py").read().split("def inputs")[0])
rng = np.random.default_rng(5)
def hin(e):
    out = []
    for j in (400, 450, 500, 550):
        for k in (0, 1):
            a = np.zeros(2 * N); a[k * N + j] = cha[j] / np.cosh(j * e); out.append(a)
    for r in range(8):
        a = np.zeros(2 * N)
        for k in (0, 1):
            c = np.zeros(N); c[300:] = rng.standard_normal(N - 300) * np.exp(-rng.uniform(0, 0.02) * jn[300:])
            a[k * N:(k + 1) * N] = c * cha
        a /= sup(a, e)
        out.append(a)
    return out
X = hin(EM)
ages = (1, 2, 5, 10, 20, 30)
ends = sorted(set(list(range(30, 280, 10)) + [253, 279]))
tab = {}
for c in ends:
    for a in ages:
        m = 0.0
        for x0 in X:
            x = x0.copy()
            for g in range(c - a, c):
                x = Us[g] @ x
            m = max(m, sup(x, EM) / sup(x0, EM))
        tab[(c, a)] = m
print("g_a = largest sup growth E_eta_m to E_eta_m of single-degree (400..550) and random (300..550) unit-sup data, chains ending at c")
print("c    " + " ".join(f"a={a:<7d}" for a in ages))
for c in ends:
    print(f"{c:<4d} " + " ".join(f"{tab[(c, a)]:<9.4g}" for a in ages))
for a in ages:
    cm_ = max(ends, key=lambda c: tab[(c, a)])
    print(f"worst a={a}: {tab[(cm_, a)]:.4g} at c = {cm_}")
