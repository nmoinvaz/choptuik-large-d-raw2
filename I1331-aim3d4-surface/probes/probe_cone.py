"""probe_cone.py SOL J W...: where the past light cone sits at the first zero in the frame of width W: the ingoing ray that starts at
the cone of the slice five before the zero (X = 1) is traced along with the run."""
import sys

import numpy as np

sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/wip-i1331-aim3d4/solver/matter')
import aim_three_d4 as T  # noqa: E402

A, D4, OS = T.A, T.D4, T.D4.OS
sol, J = int(sys.argv[1]), int(sys.argv[2])
f = A._flow(J)
margin = 1.4
F = D4.data('in', sol, f, margin, D4.before_zero('in', sol, 5))
z = A.evolve(f, F, A.CUT, stop_at=1, cutting=False)['zeros'][0]


def speed(G, y):
    Fx = f.D @ G
    wv = (A.N - 1) / 2 * (f.Aw @ np.exp(f.x2 * (f.A1 @ (Fx * Fx))))
    return -(OS.bary(f.x, f.bw, np.array([y])) @ wv)[0] + wv[-1] * y


x, ls, u, h = 1 / margin, 0.0, 0.0, f.dt
while True:
    F1, ls1, u1, _ = f.step(F, ls, u, h)
    k1 = speed(F, x)
    k2 = speed(F1, x + h * k1)
    x1 = x + h / 2 * (k1 + k2)
    if u1 >= z['u']:
        t = (z['u'] - u) / (u1 - u)
        x, ls = x + t * (x1 - x), ls + t * (ls1 - ls)
        break
    F, x, ls, u = F1, x1, ls1, u1
print(f'solution {sol}, J {J}: at the zero the past light cone is at x = {x:.4f} of the uncut domain')
for w in map(float, sys.argv[3:]):
    T.widen(w)
    lam = D4.frame(f, A.CUT, z['S'], 0.0, 0.0) * np.exp(0)
    print(f'   w {w:g}: frame is {lam:.4f} of that domain, so the cone is at x = {x / lam:.4f} of the frame ({lam / x:.3f} cone radii)')
