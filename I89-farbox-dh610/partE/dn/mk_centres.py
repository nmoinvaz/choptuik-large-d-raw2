"""M 33, J 90 centres at D 100 (e = 1/98) and D 175 (e = 1/173) by Newton from the 4-state polynomial (as cheb_wide.py)"""
import sys, time, numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
sys.argv = sys.argv[:1]
import far_box_pilot as fp, conv
S = "/home/nathan/Source/out-i89box/"
files = [S + "states/m33_150.npz", S + "states/m33_130.npz", S + "states/m33_115.npz", S + "partB/box100n/nodes/node6_0.010052535866.npz"]
for D in (100, 175):
    e = 1 / (D - 2); xg, dxg, M, J, r0 = fp.poly(files, e + 0j); t = conv.Conv(M, J, r0, e); t0 = time.time(); xs, res, st = t.newton(xg.real)
    conv.save(S + f"partE/dn/c33_D{D}.npz", t, xs); print(f"D {D} e {e!r} |R| {res:.1e} step {st:.1e} {time.time() - t0:.0f} s", flush=True)
