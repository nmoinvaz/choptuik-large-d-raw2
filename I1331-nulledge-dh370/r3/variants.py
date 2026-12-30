"""one run of s1:c:1 at N and p with extra program flags: peaks, zeros, verdict"""
import os, sys, json
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter")
import near_null as nn, near_null_edge as ne
N, p, name = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
extra = {}
for a in sys.argv[4:]:
    k, v = a.split("=")
    extra[k] = float(v)
work = "/home/nathan/Source/out-nulledge/r3/work"
os.makedirs(work, exist_ok=True)
mk = ne.maker("s1:c:1")
d = os.path.join(work, name + ".txt")
rc = extra.pop("rcutf", 1.0)
nn.write_data(d, mk.n, mk.r, mk.phi + mk.S * p * mk.h, rcut=mk.R1 * rc)
fl = dict(adapt=N, theta=0.3, bh=0.9, disp=0.0, umax=30.0, nzero=12, every=20)
fl.update(extra)
r = nn.run_cone(d, name, work, **fl)
u, ph, om = ne.rows_of(r["csv"])
os.remove(r["csv"]); os.remove(d)
zeros, peaks = ne.swing_peaks(u, ph, om, r["verdict"] == "black_hole")
print(json.dumps(dict(name=name, N=N, p=p, extra=extra, verdict=r["verdict"], u=r["u"], steps=r["steps"],
                      regrids=r["regrids"], zeros=zeros, peaks=peaks)))
