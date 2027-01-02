# size of the solutions near D 4.7: the cone integral of flow_period.py cone() and the center field
import math, sys, numpy as np
sys.argv = sys.argv[:1]
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/seven/solver/newmath")
import flow_period as fp

rows = [(6, "s6/sol_s6_5_G2.txt"), (6, "s6/walk_s6_4.7.txt"), (6, "s6/sol_s6_4.5_G2.txt"), (6, "s6/sol_s6_4_G2.txt"),
        (7, "../walk/sol/s7_6_G1.txt"), (7, "../walk/sol/s7_5_W.txt"), (7, "../walk/sol/s7_4.7668_W.txt"), (7, "../walk/sol/s7_4.69_W.txt")]
print("solution,D,period,kappa,ray_factor,rough_growth,largest_q2,sign_changes_center,largest_F")
for n, p in rows:
    D, h, u, F, t = fp.center(p)
    s, q2 = np.r_[t[:, 0], h], np.r_[t[:, 3], t[0, 3]]
    k = ((1 - q2[1:]) + (1 - q2[:-1])) @ np.diff(s) / 2
    turns = int(np.sum(np.diff(np.sign(np.r_[F, F[0]])) != 0))
    print(f"{n},{D:g},{2 * h:.6f},{k:.4f},{math.exp(k):.4g},{math.exp((D - 2) * h / 2 - k):.3e},{t[:, 3].max():.6f},{turns},{np.abs(F).max():.4g}")
