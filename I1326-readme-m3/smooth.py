"""how far the start's H is from a degree-10 polynomial in ln X next to the cone, and the cone slope against the march"""
import sys, numpy as np
sys.path.insert(0, '/Users/nathan/Worktrees/choptuik-large-d/readme/solver/newmath')
import march_from_center as m
for k in (2, 3, 4):
    P, F = m.read(k); th, steps, ends = m.march(P, F, 192, marks=(0.98, 0.99), keep=False)
    th, steps, _ = m.march(P, F, 192, marks=(0.99,), keep=True)
    h, hx = m.cone_derivative(P, F, th, slope=True)
    l, X, Xl, H, Hx = steps[-1]
    back = np.abs(h - hx * (m.value(F['radius'], th) - X) - H).max() / np.abs(H).max()
    print(k, 'march at l = 0.99 against cone value and slope carried back: %.1e' % back, 'slope march vs cone %.1e' % (np.abs(Hx - hx).max() / np.abs(hx).max()))
