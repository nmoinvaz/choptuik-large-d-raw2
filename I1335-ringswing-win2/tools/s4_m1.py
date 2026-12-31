"""solution 4, further pair m = 1: its end on the full equations, walked up in s from the resonant start; run: s4_m1.py BG"""
import sys, math, numpy as np
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
import ring_resonance as R

sol = R.Solution(4, sys.argv[1]); m = 1; s0 = 0.01
def at(D):
    mu, G = sol.at(D, sol.stencil(3.65)); h = R.Ham(mu, G, 'ham'); r = R.center(h)
    nf = R.normal_form(r['A'], r['K'], h.harmonics(r['x'], r['p'], 2 * m + 2), m)
    return r, nf, h
g = lambda D, s: at(D)[1]['omega'] - m - R.shift(at(D)[1]['kappa'], at(D)[1]['F'], s)
Da, Db = 3.72, 3.70; ga, gb = g(Da, s0), g(Db, s0)
for _ in range(20):
    Da, Db, ga = Db, Db - gb * (Db - Da) / (gb - ga), gb; gb = g(Db, s0)
    if abs(Db - Da) < 1e-7:
        break
r, nf, h = at(Db)
c = R.substitute(R.substitute(h.harmonics(r['x'], r['p'], 2 * m + 2)[m], nf['T']), R.ZQ)[1, 0]
w0 = -np.cbrt(s0 * nf['F'] / (2 * nf['kappa'])) * np.conj(c) / abs(c)
dq = nf['T'] @ (math.sqrt(2) * np.array([w0.real, w0.imag]))
x = r['x'] + dq[0]; u = np.array([x, x * (r['p'] + dq[1]), Db])
print(f'leading start at s {s0}: D {Db:.6f} x {u[0]:.5f} y {u[1]:.5f}', flush=True)
E = R.End(sol, 'ham'); sig = s0 ** (1 / 3); path = []; step = 0.07
q = E.solve(u, s0); assert q is not None, 'no end at the start'
path.append((sig, q[0])); print(f'  s {s0:g}: D_end {q[0][2]:.6f}', flush=True)
while sig < 1 - 1e-12 and step > 2e-3:
    nxt = min(1.0, sig + step)
    guess = path[-1][1] if len(path) < 2 else path[-1][1] + (path[-1][1] - path[-2][1]) * (nxt - sig) / (sig - path[-2][0])
    q = E.solve(guess, nxt ** 3)
    if q is None or np.abs(q[0] - guess).max() > 0.08:
        step /= 2; continue
    sig = nxt; path.append((sig, q[0])); step = min(0.07, step * 1.4)
    print(f'  s {sig ** 3:.5f}: D_end {q[0][2]:.6f} x {q[0][0]:.5f} y {q[0][1]:.5f}', flush=True)
if sig > 1 - 1e-12:
    print(f'END m=1 at full pulsing: D {path[-1][1][2]:.6f}; rotation {R.rotation(q[1], q[2]):.4f}')
else:
    print(f'the end is lost above s = {sig ** 3:.3f}')
