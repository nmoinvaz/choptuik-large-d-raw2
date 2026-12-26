"""diag2.py STATE D M N U0: the first Newton step from the field residual and from the cone residual apart, by block,
harmonic and radius.  Imports log_colloc.py unchanged."""
import importlib.util
import sys

import numpy as np

CODE = "/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-s6-log/solver/inner_conv/log_colloc.py"
spec = importlib.util.spec_from_file_location("lc", CODE)
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)

path, D, M, N, u0 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
s = lc.Log(D, M, N, "1.3", u0, "n1")
x = lc.start(s, path)
s.join(x)
f, J = s.res(x, True)
F = lc.Factors(J, 2 * s.K + 30)
k, m, nf = 2 * s.K, s.N + 1, s.nf
U = s.u.h.ravel()


def show(name, d):
    print(f"{name}: largest {np.abs(d).max():.3e}, dw {d[-1]:+.3e}, ln h {np.abs(d[nf:-1]).max():.3e}")
    print("   ln h by entry (mean, then cos and sin parts of 2 4 6 ...): " + " ".join(f"{v:+.1e}" for v in d[nf:nf + 9]))
    for label, block in (("y", d[:nf // 2]), ("z", d[nf // 2:nf])):
        a = np.abs(block.reshape(k, m))
        print(f"   {label} by harmonic: " + " ".join(f"{a[2 * j:2 * j + 2].max():.1e}" for j in range(s.K)))
        print(f"   {label} by point: " + " ".join(f"U={U[i]:.2g}:{a[:, i].max():.1e}" for i in range(0, m, 8)))


for name, keep in (("field residual alone", slice(0, nf)), ("cone residual alone", slice(nf, -1))):
    g = np.zeros_like(f.h)
    gl = np.zeros_like(f.h)
    g[keep], gl[keep] = f.h[keep], f.l[keep]
    show(name, F.solve(lc.DD(-g, -gl)).h)
