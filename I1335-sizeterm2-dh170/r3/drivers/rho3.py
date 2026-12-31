"""c and its pieces from the order 3 sums at several Cauchy radii (the order 2 sources keep their radius).
    rho3.py STATE J WORK GUESS RHO [RHO ...]"""
import sys
import numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath")
import size_match as sm

state, J, work, guess = sys.argv[1], int(sys.argv[2]), sys.argv[3], complex(sys.argv[4])
rhos = [float(v) for v in sys.argv[5:]]
ch = sm.Chain(state, J, 36, guess, work=work, procs=2)
ch.orders()
ch.second((2, 4))
ch.round()
ch.second((0,))
for rho in rhos:
    o3 = sm.third_order(ch.o, ch.g, rho=rho, procs=2, pieces=True)
    d = sm.pole_data(o3)
    pc = sm.piece_data(o3, d)
    print("rho %g c_ell %s c_fd %s" % (rho, d["c_ell"], d["c_fd"]), flush=True)
    for k, v in pc.items():
        print("rho %g piece %s c_ell %s" % (rho, "_".join(str(a) for a in k), v[0]), flush=True)
