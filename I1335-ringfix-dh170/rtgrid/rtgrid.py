import sys, numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/ringfix/solver/newmath")
import ring_map as rm, light_rays_higher as H
S = H.rt_state_class(rm.lr)
for f in sys.argv[1:]:
    bg = S(f)
    got = rm.search(bg, np.array([[0.1546562, 0.1841583], [-0.057256641, -0.45102252]]), 200, 50)
    print(f, " | ".join(f"x {o[0]:.9f} turns {o[2]:.8f} trace {o[3]:.6f}" for o in got), flush=True)
