import sys
sys.path.insert(0, r"D:/choptuik-whytwo/solver/newmath")
sys.path.insert(0, r"D:/choptuik-whytwo/solver")
import why_two as w

dirs = {"in": r"D:/choptuik-whytwo-out/in/states", "d5": None, "mid": None}
J = int(sys.argv[1])
lam0 = w.lobes_guess(4.0, 3.97)
slope = -0.6 + 0j
base = None
for k in (0, -2, -1, 1, 2):
    D = round(3.97 + 0.01 * k, 4)
    bg = w.Bg(w.state_path(D, dirs, 64))
    guess = lam0 if k == 0 else base + k * 0.01 * slope
    lam, ok, _, _, ratio = w.solve(bg, 4.0, guess, J=J, us=0.15, tol=1e-9)
    if k == 0:
        base = lam
    print(f"J {J} D {D}: root {lam.real:+.7f} {lam.imag:+.7f}i ok {ok} Im - 3 omega {lam.imag - 3 * bg.om:+.6f}", flush=True)
