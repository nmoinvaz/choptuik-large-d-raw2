import sys, numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt")
import cone_matrix as cm
R = "/home/nathan/Source/out-exmat"
G, nc = 280, 550
tg = cm.tangent_class()(f"{R}/r1/orbit/orbit.npz", f"{R}/in/I1326-exist2/s2_n80_h3.npz", 0.22, nc)
N = tg.b.N
Us, Es, info = cm.load_groups(f"{R}/r1/groups", G)
EA, ES, EM = 0.22, 0.215, 0.215 + 6.637e-4
th = np.linspace(0, 2 * np.pi, 4000, endpoint=False)
jn = np.arange(N)
V = {e: np.polynomial.chebyshev.chebvander(np.cosh(e + 1j * th), N - 1) for e in (ES, EM)}
cha = np.cosh(EA * jn)

def sup(a, e):
    """larger sup over the two components of the coefficient vector a (eta_a basis) on the boundary of E_e"""
    return max(np.abs(V[e] @ (a[k * N:(k + 1) * N] / cha)).max() for k in (0, 1))

def inputs(e):
    out = []
    for j in (0, 1, 5, 20, 50, 100, 200, 300, 400, 500, 550):
        for k in (0, 1):
            a = np.zeros(2 * N)
            a[k * N + j] = cha[j] / np.cosh(j * e)
            out.append((f"T{j}c{k}", a))
    rng = np.random.default_rng(3)
    for r in range(6):
        a = np.zeros(2 * N)
        for k in (0, 1):
            c = rng.standard_normal(N) * np.exp(-rng.uniform(0, 0.3) * jn)
            a[k * N:(k + 1) * N] = c * cha
        a /= sup(a, e)
        out.append((f"rand{r}", a))
    return out

def growth(groups, ein, eout):
    res = {}
    for name, a in inputs(ein):
        x = a.copy()
        s0 = sup(x, ein)
        for g in groups:
            x = Us[g] @ x
        res[name] = sup(x, eout) / s0
    return res

def line(tag, res):
    hi = {k: v for k, v in res.items() if k.startswith(("T400", "T500", "T550"))}
    lo = {k: v for k, v in res.items() if k.startswith(("T0", "T1c", "T5c", "T20", "T50", "T10"))}
    print(f"{tag}: max {max(res.values()):.4g} at {max(res, key=res.get)}, T400-550 {min(hi.values()):.4g} to {max(hi.values()):.4g}, random {min(v for k, v in res.items() if k.startswith('rand')):.4g} to {max(v for k, v in res.items() if k.startswith('rand')):.4g}", flush=True)

for (ein, eout, nm) in ((EM, EM, "eta_m to eta_m"), (ES, ES, "eta* to eta*"), (ES, EM, "eta* to eta_m"), (EM, ES, "eta_m to eta*")):
    for g in (0, 1, 100, 253, 279):
        line(f"one group {g:3d}, {nm}", growth([g], ein, eout))
c = 253
for a in (1, 2, 5, 10, 20, 40, 60, 100, 150, 253):
    for (ein, eout, nm) in ((EM, EM, "eta_m to eta_m"), (ES, ES, "eta* to eta*")):
        line(f"chain of {a:3d} groups ending at {c}, {nm}", growth(range(c - a, c), ein, eout))
