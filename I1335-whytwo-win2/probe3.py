import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-whytwo/solver/newmath')
import why_two as w
dirs = {"in": "D:/choptuik-whytwo-out/in/states", "d5": "D:/choptuik-whytwo-out/in/holes"}
bg = w.Bg(w.state_path(3.85, dirs))
for l, lam in ((1.1625, 0.554-1.347j), (1.15, 0.56-1.385j),(1.1,0.58-1.54j)):
    p = w.Why(bg, l, J=16); p.build()
    for x0 in (2e-4, 5e-5):
        p.x0 = x0; p.precompute([x0])
        ev = np.linalg.eigvals(p.centre_matrix(x0, lam))
        ev = ev[np.argsort(-ev.real)]
        print(l, lam, x0, 'n>-1:', (ev.real > -1).sum(), 'want', p.nE + p.nO, 'top', np.round(ev[:3],3), 'around', np.round(ev[64:71],3))
