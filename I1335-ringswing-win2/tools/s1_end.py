"""solution 1's second pair: the D where its two rings meet (trace 2 at full pulsing), and the rotation number there; run: s1_end.py BG D0 [BG...]"""
import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
import ring_resonance as R

sol = R.Solution(1, sys.argv[1]); D0 = float(sys.argv[2])
mu, G = sol.at(D0); st = R.center(R.Ham(mu, G, 'mean'))
z = np.array([st['x'], st['x'] * st['p']])
for s in np.linspace(0, 1, 41):
    q = R.ring_rotation(sol, D0, z, s); z = np.array([q['x'], q['y']])
print(f'ring at D {D0}: x {q["x"]:.6f} y {q["y"]:+.6f} trace {q["tr"]:+.4f} rotation {q["rot"]:.4f}')
E = R.End(sol, 'ham')
r = E.solve((q['x'], q['y'], D0 + 0.004), 1.0, quiet=True)
if r:
    u, M, rot, res = r
    print(f'END: D {u[2]:.6f} x {u[0]:.6f} y {u[1]:+.6f} rotation {R.rotation(M, rot):.5f} trace {M[0, 0] + M[1, 1]:+.6f}')
else:
    print('no end found from here')
