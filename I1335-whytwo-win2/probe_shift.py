import sys
sys.path.insert(0, r"D:/choptuik-whytwo/solver/newmath")
sys.path.insert(0, r"D:/choptuik-whytwo/solver")
import why_two as w

dirs = {"in": r"D:/choptuik-whytwo-out/in/states", "d5": r"D:/choptuik-whytwo-out/in/holes", "mid": None}
for D in (4.0, 3.96, 5.0):
    bg = w.Bg(w.state_path(D, dirs))
    for J in (12, 16, 24):
        lam, ok, _, _, ratio = w.solve(bg, 1, 1.002 + 0.001j, J=J, gauge=1.0, tol=1e-9)
        print(f"D {D} M {bg.M} J {J}: {lam.real:.7f} {lam.imag:+.7f}i ok {ok} ratio {ratio:.1e}", flush=True)
