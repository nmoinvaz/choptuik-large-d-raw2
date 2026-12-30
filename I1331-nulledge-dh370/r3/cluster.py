"""one run of s1:c:1 with the initial nodes re-spaced toward the outer edge: r = R1 (1-(1-x)^k), NN nodes, phi by cubic spline"""
import os, sys, json
import numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter")
import near_null as nn, near_null_edge as ne
N, p, name, k, NN = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], float(sys.argv[4]), int(sys.argv[5])
work = "/home/nathan/Source/out-nulledge/r3/work"
os.makedirs(work, exist_ok=True)
mk = ne.maker("s1:c:1")
phi = mk.phi + mk.S * p * mk.h
m = mk.r <= mk.R1 * (1 + 1e-12)
cs = CubicSpline(mk.r[m], phi[m])
x = np.linspace(0, 1, NN)
r = mk.R1 * (1 - (1 - x) ** k)
d = os.path.join(work, name + ".txt")
nn.write_data(d, mk.n, r, cs(r), rcut=mk.R1)
r_ = nn.run_cone(d, name, work, adapt=N, theta=0.3, bh=0.9, disp=0.0, umax=30.0, nzero=12, every=20)
u, ph, om = ne.rows_of(r_["csv"])
os.remove(r_["csv"]); os.remove(d)
zeros, peaks = ne.swing_peaks(u, ph, om, r_["verdict"] == "black_hole")
print(json.dumps(dict(name=name, N=N, p=p, k=k, NN=NN, verdict=r_["verdict"], u=r_["u"], steps=r_["steps"],
                      regrids=r_["regrids"], zeros=zeros, peaks=peaks)))
