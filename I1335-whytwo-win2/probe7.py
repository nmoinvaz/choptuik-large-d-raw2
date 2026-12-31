import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-whytwo/solver/newmath')
import why_two as w
dirs = {"in": "D:/choptuik-whytwo-out/in/states", "d5": "D:/choptuik-whytwo-out/in/holes"}
for D in (3.85, 3.96, 4.0, 5.0):
    bg = w.Bg(w.state_path(D, dirs))
    bg.gap(0.1)
    xs, g = bg._gap
    i = np.argmin(g)
    print(D, 'min c-x', g[i], 'at', xs[i], 'omega', bg.om, 'phase per 4e-3 step at J16', bg.om*33*4e-3/g[i])
