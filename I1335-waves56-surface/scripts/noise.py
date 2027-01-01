import sys, time, numpy as np
sys.argv = ["x"]; sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
import flow_polar as F
from numpy.polynomial import chebyshev as C
nt = 256
u = np.cos(np.pi * np.arange(41) / 40)
xis = 0.2 + 0.01 * (1 - u) / 2
nf = F.NullFrame("C:/Users/nathan/Source/out-waves56/tab/s4_4.5.npz", nt, xis)
def rough(a):
    c = np.linalg.solve(C.chebvander(u, 40), a)
    return float(np.abs(c[15:]).max())
X = np.array([nf.u[float(x)][:nt] for x in xis]); K = np.array([nf.u[float(x)][nt:] for x in xis])
v = np.array([nf.of(nf.tb - 2 * np.arctanh(x)) for x in xis])
G, gb, g1 = (np.array(z) for z in zip(*[nf.T(v[i], X[i]) for i in range(41)]))
sl = np.array([nf.slope(v[i] % nf.h) for i in range(41)])
for name, a in (("X", X), ("K", K), ("s", v), ("G", G), ("g1", g1), ("slope", sl)):
    print("%-6s roughness %.1e" % (name, rough(a)))
ex = F.Slices.fields(nf.S, v[20], X[20])
print("table against series on the rays: %.1e %.1e" % (np.abs(ex[0] - G[20]).max(), np.abs(ex[1] - gb[20]).max()))
