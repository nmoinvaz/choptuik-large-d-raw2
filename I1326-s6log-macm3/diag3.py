"""diag3.py STATE D M:N:UEND:U0 ...: for each setting, the start's largest residual, where it is, and the size of the
first Newton step.  One Jacobian each, no solve.  Imports log_colloc.py unchanged."""
import importlib.util
import sys
import time

import numpy as np

CODE = "/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-s6-log/solver/inner_conv/log_colloc.py"
spec = importlib.util.spec_from_file_location("lc", CODE)
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)

path, D = sys.argv[1], sys.argv[2]
for setting in sys.argv[3:]:
    M, N, uend, u0 = setting.split(":")
    M, N, t = int(M), int(N), time.time()
    s = lc.Log(D, M, N, uend, u0, "n1")
    x = lc.start(s, path)
    s.join(x)
    f, J = s.res(x, True)
    k, m, nf = 2 * s.K, s.N + 1, s.nf
    U = s.u.h.ravel()
    where = []
    for name, block in (("Y", f.h[:nf // 2]), ("Z", f.h[nf // 2:nf])):
        a = np.abs(block.reshape(k, m))
        p, h = a.max(0).argmax(), a.max(1).argmax()
        where.append(f"eq {name} {a.max():.1e} at U={U[p]:.3g} harmonic {2 * (h // 2) + 1}")
    try:
        F = lc.Factors(J, 2 * s.K + 30)
        d = F.solve(-f).h
        step = f"first step {np.abs(d).max():.2e} dw {d[-1]:+.2e}; {F.info}"
    except lc.Weak as error:
        step = f"no step: {error}"
    print(f"D {D} M {M} N {N} uend {uend}: {'; '.join(where)}; cone eq {np.abs(f.h[nf:-1]).max():.1e}; {step}; {time.time() - t:.0f} s", flush=True)
