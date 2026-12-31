import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-whytwo/solver/newmath')
import why_two as w
dirs = {"in": "D:/choptuik-whytwo-out/in/states", "d5": "D:/choptuik-whytwo-out/in/holes"}
bg = w.Bg(w.state_path(3.85, dirs)); om=bg.om
for l, g in ((1.035, 0.66-1.8144j), (1.02, 0.62-1.8144j), (1.02, 0.72-1.8144j), (1.0,0.7-1.8144j)):
    lam, ok, p, fixed, ratio = w.solve(bg, l, g, J=16, tol=1e-7)
    print(l, g, lam, abs(lam.imag)-om, ok, ratio, flush=True)
