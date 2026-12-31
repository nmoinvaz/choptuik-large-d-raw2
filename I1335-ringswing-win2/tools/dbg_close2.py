import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
import ring_resonance as R
sol = R.Solution(1, 'D:/choptuik-ringswing-out/bg/lowall')
mu, G = sol.at(3.005)
keep = R.XLO
for xlo in (keep, 0.01, 0.006, 0.004, 0.002):
    R.XLO = xlo; R.XG = np.arange(xlo, R.XHI + R.HX / 2, R.HX)
    q = R.closed_ray(R.Field(mu, G, 'mean', 1.0), (0.127129, -7.89801), tol=1e-10)
    print('XLO', xlo, None if q is None else (q['x'], q['y'], q['tr'], q['rot'], q['res']), flush=True)
R.XLO = 0.004; R.XG = np.arange(0.004, R.XHI + R.HX / 2, R.HX)
for ns in (800, 3200):
    q = R.closed_ray(R.Field(mu, G, 'mean', 1.0, nsteps=ns), (0.127129, -7.89801), tol=1e-9)
    print('steps', ns, None if q is None else (q['x'], q['y'], q['tr'], q['rot'], q['res']), flush=True)
