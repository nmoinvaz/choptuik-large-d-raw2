"""Task A: far_box_close's test at node8's certified constants times a factor f for the quantities carried between nodes (box150n's nB, nF, kz2 as stand-ins for D 100)"""
import sys, json
f = float(sys.argv[1]); dn = sys.argv[2]; kz = float(sys.argv[3]); A = sys.argv[:]
ARGS = sys.argv[:]; sys.argv = ["far_box_close.py", "--Bg=1e4", "--rhog=3", "--Nsim=41"]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
import far_box_close as fc
n8 = json.load(open("/home/nathan/Source/out-i89box/step5/node8.json")); print([k for k in n8][:30])
rec = json.loads(open("/home/nathan/Source/out-i89box/partB/box150n/box150n.jsonl").readline())
q0 = dict(a=0.05115490521271427, adag=89002035.80356462, bN=0.594755324171342, bQ=0.1077441, c=0.07069965349658705, dN=0.3908262434882507 if dn == "cert" else 0.38057419, d2=0.16192, dH=float(__import__("os").environ.get("DH","0.6114")), kz2=kz)
q = {k: v * f for k, v in q0.items()}
import numpy as np
ks, qf = rec["ks"], rec["q_fit"]
def model(a_):
    out = list(a_[:ks + 1]); out += [out[-1] * qf ** j for j in range(1, fc.KMAX - ks)]; return np.array(out)
Kc = int(A[5]) if len(A) > 5 else 7; Nn = int(A[6]) if len(A) > 6 else 13
import os
if os.environ.get("CHEB"):
    ck = [4.982, 6.385e-2, 8.811e-4, 1.430e-5, 2.472e-7, 4.385e-9, 7.906e-11, 1.430e-12]; ks, qf = 7, float(os.environ["CHEB"]); rec["nB"] = ck; rec["nF"] = ck
br = fc.BoxR(model(rec["nB"]), model(rec["nF"]), Kc, Nn, 1.9e-16, 3.43e-16, q["a"])
t = fc.closing(q, br)
print(f"f {f} dN {dn} kz2 {kz}: ", json.dumps({k: v for k, v in (t or {}).items() if k != "arb"}), "R info", br.info)
print("q", {k: float('%.4g' % v) for k, v in q.items()})
