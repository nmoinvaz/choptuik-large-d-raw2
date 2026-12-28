import sys, numpy as np, time
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
sys.argv = sys.argv[:1]
import far_box_pilot as fp, conv
O = "/home/nathan/Source/out-i89box/partB/pilot/"; S = "/home/nathan/Source/out-i89box/"
files = [S + "states/m33_150.npz", S + "states/m33_130.npz", S + "states/m33_115.npz", S + "partB/box100n/nodes/node6_0.010052535866.npz"]
ea, eb = 1 / 173, 1 / 98; ec, h = (ea + eb) / 2, (eb - ea) / 2; rho = 3.0
el = ec - h * (rho + 1 / rho) / 2
xg, dxg, M, J, r0 = fp.poly(files, el + 0j); t = conv.Conv(M, J, r0, el); t0 = time.time(); xs, res, st = t.newton(xg.real)
conv.save(O + "left_rho3.npz", t, xs); print("left rho 3 e", el, "D", 2 + 1 / el, "|R|", res, st, "omega", xs[-1], f"{time.time()-t0:.0f} s", "guess error", np.linalg.norm(xg.real - xs), flush=True)
