import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
import ring_resonance as R
sol = R.Solution(1, 'D:/choptuik-ringswing-out/bg/lowall')
mu, G = sol.at(3.005)
for ns in (800, 3200, 12800):
    R.KW['nsteps'] = str(ns)
    fd = R.Field(mu, G, 'mean', 1.0, nsteps=ns)
    z = np.array([0.127129, -7.89801]).reshape(2, 1)
    out = []
    for it in range(6):
        zT, P, rot, phi, ins = R.integrate(fd, z)
        r = (zT - z)[:, 0]; M = P[:, :, 0]; out.append(f'{np.abs(r).max():.1e}')
        if not ins[0]:
            out.append('left the domain'); break
        dz = np.linalg.solve(M - np.eye(2), r); z = z - min(1.0, 0.03 / max(abs(dz[0]), 1e-30), 0.5 / max(abs(dz[1]), 1e-30)) * dz.reshape(2, 1)
    print(fd.nsteps, 'residuals', out, 'x %.6f y %.5f trace %.4f rot %.5f' % (z[0, 0], z[1, 0], np.trace(M), R.rotation(M, rot[0])), flush=True)
