"""one run of s2:a:1 at strength p with the cone data cut at X R1 (rcut = min(X, 1) R1), N 640: does the data beyond the ingoing ray matter"""
import os, sys, json
import numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter")
import near_null as nn, near_null_edge as ne
N, p, X = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
spec = sys.argv[4] if len(sys.argv) > 4 else "s2:a:1"
work = "/home/nathan/Source/out-nulledge/r6/work"
os.makedirs(work, exist_ok=True)
mk = ne.maker(spec)
phi = mk.phi + mk.S * p * mk.h
m = mk.r <= mk.R1 * X * (1 + 1e-12)
name = "trunc_%s_N%d_p%g_X%g" % (spec.replace(":", "_"), N, p, X)
d = os.path.join(work, name + ".txt")
nn.write_data(d, mk.n, mk.r[m], phi[m], rcut=mk.R1 * min(X, 1.0))
r_ = nn.run_cone(d, name, work, adapt=N, theta=0.3, bh=0.9, disp=0.0, umax=30.0, nzero=12, every=20)
u, ph, om = ne.rows_of(r_["csv"])
os.remove(r_["csv"]); os.remove(d)
zeros, peaks = ne.swing_peaks(u, ph, om, r_["verdict"] == "black_hole")
print(json.dumps(dict(name=name, spec=spec, N=N, p=p, X=X, verdict=r_["verdict"], u=r_["u"], steps=r_["steps"],
                      regrids=r_["regrids"], zeros=zeros, peaks=peaks)), flush=True)
