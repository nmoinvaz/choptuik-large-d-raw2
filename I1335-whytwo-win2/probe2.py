import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-whytwo/solver/newmath')
import why_two as w
dirs = {"in": "D:/choptuik-whytwo-out/in/states", "d5": "D:/choptuik-whytwo-out/in/holes"}
bg = w.Bg(w.state_path(4.0, dirs))
for l in (1.770, 1.774, 1.776, 1.778, 1.780, 1.782, 1.784, 1.786):
    out = []
    for g in (0.085+0j, 0.105+0j, 0.098+0.012j):
        lam, ok, p, fixed, ratio = w.solve(bg, l, g, J=16, tol=1e-9)
        out.append(f"{lam.real:+.6f}{lam.imag:+.6f}i{'' if ok else ' (no)'}")
    print(l, out, flush=True)
