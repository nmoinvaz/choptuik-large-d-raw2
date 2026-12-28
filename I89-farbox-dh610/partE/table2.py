"""Table with the true maxima over the D of a box: block M, N nodes, one box or the D 120 split; separate maxima against sum first (Lemma S) for Z.
Quantities per D from dn/dN_D<D>.json (float a_dag, bN, c, dN at M 29 and 33, M2 41) plus the D 100 certified offsets of node8 (cert - float); M 37 and 41 at D 100 from partB/dN/dN_vs_M90b.log, scaled to the other D by the M 33 ratios.
usage: table2.py [--sumfirst] > table2.md"""
import sys, json, math, os
import numpy as np
SF = "--sumfirst" in sys.argv; MOCK = "--mock" in sys.argv; sys.argv = ["far_box_close.py", "--Bg=1e4", "--rhog=3", "--Nsim=41"]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
import far_box_close as fc, far_box_plan as bp
from flint import arb
H1 = 2.211867405921906e-3; DS = (100, 115, 130, 150, 175); E = {D: 1 / (D - 2) for D in DS}
n8 = json.load(open("/home/nathan/Source/out-i89box/step5/node8.json")); OFF = {k: n8["cert"][k] - n8["float"][k] for k in n8["cert"]}
DN = {D: json.load(open(f"/home/nathan/Source/out-i89box/partE/dn/dN_D{D}.json")) for D in DS if os.path.exists(f"/home/nathan/Source/out-i89box/partE/dn/dN_D{D}.json")}
if MOCK:
    f0 = n8["float"]; DN = {D: {m: dict(a_dag=f0["a_dag"], bN=f0["bN"], c=f0["c"], dN=f0["dN"] * (0.35 / 0.38057 if m == "33" else 1) * (1 - 0.1 * (0.0102 - E[D]) / 0.0044)) for m in ("29", "33")} for D in DS}
R90 = {29: None, 33: 0.3523992, 37: 0.3256349, 41: 0.3003976}
NB = {29: 2730, 33: 3094, 37: 3458, 41: 3822}
CONV33 = 0.3523992 - 0.35223461934778716; CONV = {37: 0.3256354 - 0.3256349, 41: 0.3005232 - 0.3003976}
KDN = {29: 1.0, 33: 0.9, 37: 0.9, 41: 0.9}
ck = [4.982, 6.385e-2, 8.811e-4, 1.430e-5, 2.472e-7, 4.385e-9, 7.906e-11, 1.430e-12]; KS, QF = 7, 0.0182
q0 = dict(a=0.05115490521271427, adag=89002035.80356462, bN=0.594755324171342, bQ=0.1077441, c=0.07069965349658705, dN=0.3908262434882507, d2=0.16192)
E3 = np.array([1 / 173, 1 / 135, 1 / 98]); DH3 = np.array([0.438527, 0.502111, 0.611440]); KZ3 = np.array([4923.39, 5834.36, 7673.82]) * 8444.49 / 7673.82
def model(a_): out = list(a_[:KS + 1]); out += [out[-1] * (QF * fc_h[0] / H1) ** j for j in range(1, fc.KMAX - KS)]; return np.array(out)
fc_h = [H1]
def qD(D, M):
    """certified-style constants at one D and block M"""
    if D not in DN: return None
    r = DN[D]; m = str(M) if str(M) in r else "33"; s = r[m]; ratio = 1.0
    if M > 33: ratio = R90[M] / R90[33]
    d33 = r["33"]["dN"] + CONV33
    dn = r["29"]["dN"] if M == 29 else d33 if M == 33 else d33 * (R90[M] + CONV[M]) / R90[33]
    return dict(a=q0["a"], adag=s["a_dag"] + OFF["a_dag"], bN=s["bN"] + OFF["bN"], bQ=q0["bQ"], c=s["c"] + OFF["c"], dN=dn + OFF["dN"], d2=q0["d2"])
def fac(N, rho): return min((bp.box_from_nodes(1.0, 0.0, d, N, 1e4, rho), d) for d in range(1, N))
def hours(M, nodes, t_stage_a=195.41, t_dn=556.56):
    n = NB[M]; r, c = 27726 - (n - 2730) // 1 * 0, 0
    ta = t_stage_a * (n / 2730) ** 3; cc = {29: 11806, 33: 11442, 37: 11078, 41: 10714}[M]; rr = {29: 27726, 33: 27362, 37: 26998, 41: 26634}[M]
    td = t_dn * (cc / 11806) ** 2 * rr / 27726; t = 5203.5 - 195.41 - 556.56 + ta + td
    return nodes * t / 3600, t
def box(e1, e2, N, M, dh_extra=1.05):
    h = (e2 - e1) / 2; rho = 3.0; fc_h[0] = h; f, d = fac(N, rho)
    Ds = [D for D in DS if e1 - 1e-12 <= E[D] <= e2 + 1e-12]
    es = [e1, e2]; vals = {}
    for k in ("adag", "bN", "c", "dN"):
        xs = [qD(D, M)[k] for D in DS if D in DN]; vals[k] = max(np.interp(x, [E[D] for D in DS if D in DN][::-1], xs[::-1]) for x in es + [E[D] for D in Ds])
    dh = max(np.interp(es, E3, DH3)); kz = max(np.interp(es, E3, KZ3))
    out = {}
    for tag, dx in (("m", 1.0), ("m5", dh_extra)):
        q = dict(q0, **vals); q = {k: v * f for k, v in q.items()}; q["dH"] = dh * dx * f; q["kz2"] = kz * f; qq = QF * h / H1
        fc.NSIM = N; fc.RHOG = rho
        br = fc.BoxR(model(ck), model(ck), 16, N, 1.9e-16, 3.43e-16, q["a"]); t = fc.closing(q, br)
        out[tag] = (t["margin"], t["Z"], t["radius"]) if t else (float("nan"),) * 3
    return f, d, vals, out
if __name__ == "__main__":
    print("| box | N | M | nodes | d | f | dN max | bN max | margin dH x1 | margin dH x1.05 | r_new x1.05 | hours (one node at a time, 8 threads) |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
    boxes = (("D 100-175", 1 / 173, 1 / 98, None), ("D 100-120", 1 / 118, 1 / 98, 120), ("D 120-175", 1 / 173, 1 / 118, 120))
    for M in (29, 33, 37, 41):
        for N in (21, 25, 29):
            ok = True
            for nm, (e1, e2) in (("D 100-120", (1 / 118, 1 / 98)), ("D 120-175", (1 / 173, 1 / 118))):
                f, d, v, o = box(e1, e2, N, M); hr, t = hours(M, N)
                print(f"| split {nm} | {N} | {M} | {N} (+{N}) | {d} | {f:.4f} | {v['dN']:.4f} | {v['bN']:.4f} | {o['m'][0]:.2f} | {o['m5'][0]:.2f} | {o['m5'][2]:.3e} | {2 * hr:.0f} for both |")
        for N in (41, 45, 49, 57):
            f, d, v, o = box(1 / 173, 1 / 98, N, M); hr, t = hours(M, N)
            print(f"| D 100-175 | {N} | {M} | {N} | {d} | {f:.4f} | {v['dN']:.4f} | {v['bN']:.4f} | {o['m'][0]:.2f} | {o['m5'][0]:.2f} | {o['m5'][2]:.3e} | {hr:.0f} ({t:.0f} s/node) |")
