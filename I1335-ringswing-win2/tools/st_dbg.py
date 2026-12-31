import sys
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
sys.argv = ['x', 'x']
import ring_static as S, ring_resonance as R
have = S.starts()
sol = R.Solution(2, 'D:/choptuik-ringswing-out/bg/r2')
for D0, x, y in sorted(have[(2, 'fewer turns')], key=lambda p: abs(p[0] - 3.2))[:2]:
    for D in (D0, 3.2):
        q = R.closed_ray(R.Field(*sol.at(D), 'mean', 1.0), (x, y))
        print('start D', D0, x, y, 'at', D, None if q is None else (q['x'], q['y'], q['tr'], q['res']), flush=True)
        if q is None:
            fd = R.Field(*sol.at(D), 'mean', 1.0); import numpy as np
            z = np.array([x, y]).reshape(2, 1)
            for i in range(5):
                zT, P, rot, phi, ins = R.integrate(fd, z); r = (zT - z)[:, 0]; M = P[:, :, 0]
                print('   it', i, z[:, 0], 'res', r, 'tr', np.trace(M), ins[0], flush=True)
                if not ins[0]: break
                dz = np.linalg.solve(M - np.eye(2), r); lim = min(1.0, 0.03 / max(abs(dz[0]), 1e-30), 0.5 / max(abs(dz[1]), 1e-30)); z = z - lim * dz.reshape(2, 1)
