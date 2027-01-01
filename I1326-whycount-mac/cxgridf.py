import numpy as np, sys
from cxf import own, newton
K = int(sys.argv[1]); A = np.arange(0.5, 1.3, 0.025); O = np.arange(3.0, 8.01, 0.1)
G = np.array([[complex(own(a, o, K)) for o in O] for a in A]); np.savez(f"cxgridf{K}.npz", A=A, O=O, G=G)
P = np.angle(G); w = lambda d: (d + np.pi) % (2 * np.pi) - np.pi
V = w(P[1:, :-1] - P[:-1, :-1]) + w(P[1:, 1:] - P[1:, :-1]) + w(P[:-1, 1:] - P[1:, 1:]) + w(P[:-1, :-1] - P[:-1, 1:])
print("largest step of the phase", np.abs(w(np.diff(P, axis=0))).max(), np.abs(w(np.diff(P, axis=1))).max())
for i, j in zip(*np.where(np.abs(V) > 1)):
    a, o = A[i] + .0125, O[j] + .05; r = newton(a, o, K) if (a * o) ** 2 / 2 < 40 else None
    print(f"a {a:.3f} omega {o:.2f} turn {V[i, j] / 2 / np.pi:+.0f} (a om)^2/2 {(a*o)**2/2:.2f}", [float(x) for x in r] if r else "", flush=True)
