import sys, numpy as np
sys.path.insert(0, "D:/choptuik-ringswing/solver/newmath")
argv, sys.argv = sys.argv, ["x", "curve"]
import ring_resonance as R
sol = R.Solution(4, argv[1])
z = np.array([0.2075836632, -2.156849683])
for D in (3.3, 3.297, 3.29, 3.28, 3.25):
    mu, G = sol.at(D); fd = R.Field(mu, G, "mean", 1.0)
    zz = z.reshape(2, 1).copy()
    for it in range(12):
        zT, P, rot, phi, ins = R.integrate(fd, zz)
        r = (zT - zz)[:, 0]; M = P[:, :, 0]
        print(f"D {D} it {it} x {zz[0,0]:.9f} y {zz[1,0]:.6f} res {np.abs(r).max():.2e} tr {np.trace(M):.4g} inside {bool(ins[0])}", flush=True)
        if not ins[0] or np.abs(r).max() < 1e-7:
            break
        dz = np.linalg.solve(M - np.eye(2), r); lim = min(1.0, 0.03 / max(abs(dz[0]), 1e-30), 0.5 / max(abs(dz[1]), 1e-30))
        zz = zz - lim * dz.reshape(2, 1)
    if ins[0] and np.abs(r).max() < 1e-7:
        z = zz[:, 0]
