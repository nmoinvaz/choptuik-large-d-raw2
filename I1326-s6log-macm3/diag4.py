"""diag4.py STATE D M N UEND U0 STEPS: Newton with new factors at every step, printing the residual before the step.
Imports log_colloc.py unchanged; the damping is that of its newton."""
import importlib.util
import sys

import numpy as np

CODE = "/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-s6-log/solver/inner_conv/log_colloc.py"
spec = importlib.util.spec_from_file_location("lc", CODE)
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)

path, D, M, N, uend, u0, steps = sys.argv[1:]
u0 = f"{lc.CENTER / lc.near_scale(D, M, uend, path):.3g}" if u0 == "auto" else u0
print(f"u0 {u0}", flush=True)
s = lc.Log(D, int(M), int(N), uend, u0, "n1")
x = lc.start(s, path)
s.join(x)
nf = s.nf
for it in range(int(steps)):
    f, J = s.res(x, True)
    a = np.abs(f.h)
    d = lc.Factors(J, 2 * s.K + 30).solve(-f)
    big = d.max()
    lam = min(1.0, 0.1 / abs(d.h[-1]), 5.0 / big)
    after = x + (d if lam == 1 else d * lam)
    print(f"it {it + 1}: before the step eq Y {a[:nf // 2].max():.1e} eq Z {a[nf // 2:nf].max():.1e} cone {a[nf:-1].max():.1e}; step {big:.2e} damping {lam:.2g} Delta after {s.period(after):.13f}", flush=True)
    x = after
