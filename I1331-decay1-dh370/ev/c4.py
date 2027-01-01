import sys, time, numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/decay1/solver/matter")
import ell_collapse as E

def run(A, dx=1e-3, Lg=0.05, rmax=30.0, t_end=12.0, central_dt=1e-3, r0=3.0, delta=1.0, cfl=0.3, eps=0.5, rdisp=6.0):
    n, l = 2, 0
    r = E.make_grid(dx, Lg, rmax)
    chi, X, Pt = E.initial_data(r, A, r0, delta)
    with np.errstate(all="ignore"):
        pw = np.stack([r ** (n - 1), r ** (2 * l - 1), r ** (n + 2 * l - 2), r ** (2 * l - 2), r ** (n + 2*l), r ** (n + 2*l + 1)])
    pw[1, 0] = 0.0; pw[3, 0] = 0.0
    out = E.evolve(r, chi, X, Pt, float(n), l, 0.0, t_end, cfl, eps, 0.9999, central_dt, 7.0, 0.1, 1e9, 0.0, 1, pw, rdisp,
                   1e-3 * dx * cfl, int(t_end / central_dt) + 10, 0.0)
    return dict(status=int(out[0]), t=float(out[1]), peak=float(out[2]), central=out[3])

if __name__ == "__main__":
    for A in [float(a) for a in sys.argv[1:]]:
        t0 = time.time(); o = run(A)
        c = o["central"]
        print(A, o["status"], round(o["t"], 3), round(o["peak"], 3), len(c), float(np.nanmax(np.abs(c[:, 2]))), round(time.time() - t0, 1), flush=True)
