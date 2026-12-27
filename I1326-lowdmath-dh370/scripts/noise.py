"""the step that a change of the residual by rounding makes: noise of 1e-32 of each row's largest term, and the state's own rounding, through one set of factors"""
import sys, io, contextlib
sys.path.insert(0, "tool4"); import numpy as np, log_colloc as lc, log_chain as ch
from log_colloc import DD
ch.FULL = 1e30; path, D = sys.argv[1:3]; g = np.random.default_rng(1)
for a in sys.argv[3:]:
    M, spec, ue, u0, _, cut = a.split(":"); s = ch.Pieces(D, int(M), spec, ue, u0, "n1", cut=cut); x = lc.start(s, path); s.join(x); f, J = s.res(x, True)
    with contextlib.redirect_stdout(io.StringIO()): F = s.factors(J, 2 * s.K + 30)
    o, k = s.loc[-1][:2]; r = DD(g.normal(size=s.size + 1) * 1e-32); X = s.radii[2]; q = [float(v) for v in X]; j = np.argmin(np.abs(np.array(q) - 1)); y = x * DD(1 + 0 * x.h, 1e-32 * g.normal(size=x.shape))
    d1 = F.solve(r); d2 = F.solve(s.res(y) - f); w = x.h[-1]; P = s.period(x)
    cone = r.copy(); m = cone.h[:s.nf].reshape(2, 2 * s.K, -1); m[:, :, :o] = 0; cone.h[s.nf:] = 0; d3 = F.solve(cone)
    print(a, f"spacing at the cone {q[j + 1] - q[j]:.4f}; largest step from noise 1e-32 in all rows {d1.max():.0e} (period {abs(d1.h[-1] / w * P):.0e}), in the cone's piece only {d3.max():.0e}; from rounding the state {d2.max():.0e} (period {abs(d2.h[-1] / w * P):.0e}); {F.info[-150:]}", flush=True)
