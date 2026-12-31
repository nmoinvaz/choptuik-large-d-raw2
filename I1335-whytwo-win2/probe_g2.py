import sys
sys.path.insert(0, r"D:/choptuik-whytwo/solver/newmath")
sys.path.insert(0, r"D:/choptuik-whytwo/solver")
import why_two as w
from cone_match import residual

dirs = {"in": r"D:/choptuik-whytwo-out/in/states", "d5": r"D:/choptuik-whytwo-out/in/holes", "mid": None}
for D in (5.0, 4.0):
    bg = w.Bg(w.state_path(D, dirs))
    for g in (1.0, 2.0):
        lam, ok, p, fixed, ratio = w.solve(bg, 1, 1.002 + 0.001j, J=16 if D == 5 else 24, gauge=g, tol=1e-9)
        cen, con, _ = p.mode(lam, fixed)
        res = residual(p, lam, cen, con)
        print(f"D {D} g {g} (H0 = H2 + {bg.n - 2 + g:g} K, n = {bg.n:g}): {lam.real:.7f} {lam.imag:+.7f}i ok {ok} "
              f"ratio {ratio:.1e} unused residuals {max(res.values()):.1e}", flush=True)
