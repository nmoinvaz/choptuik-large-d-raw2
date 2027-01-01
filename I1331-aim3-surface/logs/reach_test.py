"""R1 of solution 1 and 2's cone found as near_null.ConeData.reach does (bisection in r, 2 RK4 steps over all of [0, r])"""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1])
import aim_three as T
for name, stored in (("s1_D12.npz", "s1_c_2.txt"), ("s2_D12.npz", "s2_c_2.txt")):
    s = T.Series("in/cone/" + name, "in/cone/like.npz")
    tau0 = 53 * (2 * np.pi / s.f.w) / 256
    rhs = lambda r, y: np.array([np.exp(y[0] - tau0) / s.at(y[0], r * np.exp(y[0] - tau0))[1]])
    lo, hi = 0.3, 0.6
    for _ in range(40):
        mid = (lo + hi) / 2
        t = T.rk4(rhs, 0.0, [tau0], mid / 2, 2)[-1, 0]
        lo, hi = (mid, hi) if mid * np.exp(t - tau0) < 1 else (lo, mid)
    print(f"{name}: two-step R1 {mid!r}, stored R1 {T.read_cone('in/cone/' + stored)[1]!r}")
