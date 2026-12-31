import sys, json, numpy as np
sys.path.insert(0, 'D:/choptuik-whytwo/solver/newmath')
import why_two as w
dirs = {"in": "D:/choptuik-whytwo-out/in/states", "d5": "D:/choptuik-whytwo-out/in/holes", "mid": "D:/choptuik-whytwo-out/in/mid"}
for D in (4.0,4.25,4.5,4.75,5.0):
    z, m = w.state_data(w.state_path(D, dirs))
    print(D, m['M'], len(z), m['nodes'][:3], len(m['nodes']), z[-1])
# Im = 0 crossing at D 4
bg = w.Bg(w.state_path(4.0, dirs))
for l, g in ((1.76, 0.1125-0.047j+0j), (1.78, 0.1010+0.0001j), (1.779, 0.1020+0.002j), (1.781,0.1015-0.002j)):
    lam, ok, p, fixed, ratio = w.solve(bg, l, g, J=16, tol=1e-9)
    sv = np.linalg.svd(p.matching(lam, fixed), compute_uv=False)
    lam2, ok2, *_ = w.solve(bg, l, lam.conjugate()+0.002j, J=16, tol=1e-9)
    print(l, lam, ok, 'sv', sv[-1]/sv[0], sv[-2]/sv[0], sv[-3]/sv[0], 'partner', lam2)
