"""dH (Lemma C, far_weighted.bound_high at J = 90, s = 2) and K Z2~ at a node e = 1/D1, for J0 in 90, 100, 110: python dH_node.py DEN"""
import sys, os, time, json, numpy as np
DEN = float(sys.argv[1]); sys.argv = sys.argv[:1]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
import far_box_pilot as fp, conv, far_box_plan as bp
S = "/home/nathan/Source/out-i89box/"; O = S + "partD/"
files = [S + "states/m33_150.npz", S + "states/m33_130.npz", S + "states/m33_115.npz", S + "partB/box100n/nodes/node6_0.010052535866.npz"]
e = 1 / (DEN - 2) if DEN > 50 else DEN
t0 = time.time(); path = O + f"state_D{DEN:g}.npz"
if not os.path.exists(path):
    xg, dxg, M, J, r0 = fp.poly(files, e + 0j); t = conv.Conv(M, J, r0, e); xs, res, st = t.newton(xg.real); conv.save(path, t, xs); print(f"state e {e:.9f} D {2 + 1 / e:.4f} |R| {res:.1e} {time.time() - t0:.0f} s", flush=True)
fw, fq, fwh = bp.import_fw(); t1 = time.time(); fl = fw.Fields(path, bp.R_, 200, 90); print(f"Fields {time.time() - t1:.0f} s", flush=True); out = dict(D=float(fl.D), e=float(fl.e), dH={})
for J0 in (90, 100, 110):
    t1 = time.time(); out["dH"][J0] = fw.bound_high(fl, 90, 2.0, float(J0))["Op"]; print(f"D {fl.D:.4f} J0 {J0}: dH {out['dH'][J0]:.6f} ({time.time() - t1:.1f} s)", flush=True)
t1 = time.time(); out["kz2_sharp"] = bp.kz2_of(fl) * bp.KSHARP; print(f"K Z2 (K sharp) {out['kz2_sharp']:.2f} ({time.time() - t1:.0f} s)", flush=True)
json.dump(out, open(O + f"dH_D{DEN:g}.json", "w"))
