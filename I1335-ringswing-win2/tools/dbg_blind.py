import sys
import numpy as np
sys.path.insert(0, "D:/choptuik-ringswing/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import light_rays_higher as H
L = H.load_rays(); b = H.rt_state_class(L)(argv[1])
x, y = 0.184158, -0.451023
for dx, dy, n in ((0.02, 0.08, 5), (0.002, 0.008, 5)):
    zz, Phi, ang, nr, rest = L.closed_rays(b, np.linspace(x - dx, x + dx, n), np.linspace(y - dy, y + dy, n), 200, (b.XLO, 1.0))
    print(dx, dy, len(nr), sorted(nr)[:4], rest, b.XLO)
