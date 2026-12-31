import sys, time, numpy as np
sys.path.insert(0, 'D:/choptuik-whytwo/solver/newmath')
import why_two as w
dirs = {"in": "D:/choptuik-whytwo-out/in/states", "d5": "D:/choptuik-whytwo-out/in/holes"}
class S(w.Why):
    def __init__(p, *a, cfl=None, **k):
        super().__init__(*a, **k); p.stepped = cfl is not None; p.cfl = cfl
    def step(p, x):
        return p.cfl * p.bg.gap(x) / (p.om * (2 * p.J + 1))
for D, l, g in ((4.0, 2.0, -0.017+0.537j), (3.85, 1.05, 0.6444-1.7654j), (3.85, 4.0, -0.7+5.8j), (3.85, 2.0, 0.088+0.957j)):
    bg = w.Bg(w.state_path(D, dirs))
    for cfl in (None, 2.0, 1.0, 0.5):
        t = time.time()
        p = S(bg, l, J=16, cfl=cfl); p.build()
        lam, ok, fixed = p.solve(g, tol=1e-7)
        sv = np.linalg.svd(p.matching(lam, fixed), compute_uv=False)
        print(D, l, cfl, f'{lam.real:+.7f}{lam.imag:+.7f}i', ok, '%.1e %.1e %.1e' % tuple(sv[-3:]/sv[0]), 'steps', len(p.gc)+len(p.gs), f'{time.time()-t:.0f}s', flush=True)
