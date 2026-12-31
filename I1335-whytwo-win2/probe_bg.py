import sys, tempfile
sys.path.insert(0, r"D:/choptuik-whytwo/solver/newmath")
sys.path.insert(0, r"D:/choptuik-whytwo/solver")
import why_two as w

dirs = {"in": r"D:/choptuik-whytwo-out/in/states", "d5": None, "mid": None}
with tempfile.TemporaryDirectory() as tmp:
    fam = w.Family(dirs, 3.97, 64, tmp)
    g = w.lobes_guess(4.0, 3.97)[0]
    for J in (20, 16):
        base = fam.problem(4.0, J, us=0.15)
        lam, ok, fixed = base.solve(g, tol=1e-10, maxit=30)
        wl, v, den, _ = w.null_vectors(base, lam, fixed)
        for d in (1e-3, 3e-4, 1e-4, 3e-5):
            part = w.slot_slopes(fam, 4.0, J, lam, fixed, base, "background", d, wl, v, den, 0.15)
            print(f"J {J} d {d:.0e}: background both {part['both'].real:+.6f} {part['both'].imag:+.6f}i", flush=True)
