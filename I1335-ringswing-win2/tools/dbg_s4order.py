import sys
import numpy as np
sys.path.insert(0, "D:/choptuik-ringswing/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_resonance as R
sol = R.Solution(4, argv[1])
D0, r0 = R.static_fold(sol, "ham", 3.9)
st = sol.stencil(D0)
mu, G = sol.at(D0 - 0.01, st); r = R.center(R.Ham(mu, G, "ham"))
about = (r0["x"], r0["p"], R.normal_form(r["A"], r["K"], r["H"], 0)["T"])
print("D0", D0, "stencil", [round(float(sol.D[i]), 2) for i in st])
for order, kmax in ((4, 20), (5, 20), (6, 20), (3, 40)):
    for s in (0.05,):
        tw = R.Turning(sol, st, 0, s, order, about=about)
        g = R.turning_fold(tw, (0.0, 0.0, D0))
        print(order, s, None if g is None else (g[2], (g[2] - D0) / s ** 2, g[:2]))
