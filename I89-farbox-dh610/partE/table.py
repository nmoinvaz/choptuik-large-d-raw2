"""Task 2 table: factor, closing margin and node count for one box and for two boxes split at D 110, 115, 120, 130 (no new runs)"""
import sys, json, math, os
import numpy as np
sys.argv = ["far_box_close.py", "--Bg=1e4", "--rhog=3", "--Nsim=41"]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
import far_box_close as fc
import far_box_plan as bp
BG = 1e4; H1 = 2.211867405921906e-3; B_ELL = H1 * (3 - 1 / 3) / 2
EDIM = dict(zip((100, 137, 175), (0.611440, 0.502111, 0.438527)))
E3 = np.array([1 / 173, 1 / 135, 1 / 98]); DH3 = np.array([0.438527, 0.502111, 0.611440]); KZ3 = np.array([4923.39, 5834.36, 7673.82]) * 8444.49 / 7673.82
ck = [4.982, 6.385e-2, 8.811e-4, 1.430e-5, 2.472e-7, 4.385e-9, 7.906e-11, 1.430e-12]
q0 = dict(a=0.05115490521271427, adag=89002035.80356462, bN=0.594755324171342, bQ=0.1077441, c=0.07069965349658705, dN=0.3908262434882507, d2=0.16192)
KS, QF = 7, 0.0182
def model(a_, q):
    out = list(a_[:KS + 1]); out += [out[-1] * q ** j for j in range(1, fc.KMAX - KS)]; return np.array(out)
def margin(f, N, rho, Kc, dH, kz2, h, dh_extra=1.05):
    fc.NSIM = N; fc.RHOG = rho; q = {k: v * f for k, v in q0.items()}; q["dH"] = dH * dh_extra * f; q["kz2"] = kz2 * f
    qq = QF * h / H1
    br = fc.BoxR(model(ck, qq), model(ck, qq), Kc, N, 1.9e-16, 3.43e-16, q["a"]); t = fc.closing(q, br)
    return (t["margin"], t["Z"]) if t else (float("nan"), float("nan"))
def fac(N, rho):
    return min((bp.box_from_nodes(1.0, 0.0, d, N, BG, rho), d) for d in range(1, N))
def rho_for(h, mode):
    return 3.0 if mode == "rho3" else (lambda r: r)((B_ELL / h) + math.sqrt((B_ELL / h) ** 2 + 1))
def row(name, e1, e2, N, mode, Kc=16, dh_extra=1.05):
    h = (e2 - e1) / 2; rho = rho_for(h, mode); f, d = fac(N, rho); dh = np.interp(e2, E3, DH3); kz = np.interp(e2, E3, KZ3)
    m1, z1 = margin(f, N, rho, Kc, dh, kz, h, 1.0); m5, z5 = margin(f, N, rho, Kc, dh, kz, h, dh_extra)
    return dict(box=name, N=N, rho=round(rho, 2), d=d, f=round(f, 4), m=round(m1, 2), m5=round(m5, 2), dH=round(dh, 4), kz2=round(kz, 0))
if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "rho3"
