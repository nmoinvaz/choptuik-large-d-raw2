import sys, numpy as np, time
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
sys.argv = sys.argv[:1]
import far_box_pilot as fp, conv
O = "/home/nathan/Source/out-i89box/partB/pilot/"; S = "/home/nathan/Source/out-i89box/"
files = [S + "states/m33_150.npz", S + "states/m33_130.npz", S + "states/m33_115.npz", S + "partB/box100n/nodes/node6_0.010052535866.npz"]
ea, eb = 1 / 173, 1 / 98; ec, h = (ea + eb) / 2, (eb - ea) / 2
print("e_c", ec, "h", h, flush=True)
for rho in (3.0, 2.0):
    er = ec + h * (rho + 1 / rho) / 2; ey = h * (rho - 1 / rho) / 2
    # (b) top: cubic polynomial at complex e
    x, dx, M, J, r0 = fp.poly(files, complex(ec, ey)); np.savez(O + f"top_rho{rho:g}.npz", M=M, J=J, rho=r0, e=ec, x=x.real, xi=x.imag, dxr=dx.real, dxi=dx.imag)
    print("top rho", rho, "e'", ec, ey, "omega", x[-1], "d omega/de", dx[-1], flush=True)
    # (a) right end: solved real state at e = er from the cubic's real extrapolation
    xg, dxg, M, J, r0 = fp.poly(files, er + 0j); t = conv.Conv(M, J, r0, er); t0 = time.time(); xs, res, st = t.newton(xg.real)
    conv.save(O + f"right_rho{rho:g}.npz", t, xs); print("right rho", rho, "e", er, "D", 2 + 1 / er, "|R|", res, st, "omega", xs[-1], f"{time.time()-t0:.0f} s", "guess error", np.linalg.norm(xg.real - xs), flush=True)
