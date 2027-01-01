import numpy as np, sys
from cx import own
K = int(sys.argv[1]) if len(sys.argv) > 1 else 120
A = np.arange(0.05, 2.0, 0.05); O = np.arange(0.3, 9.0, 0.15)
G = np.array([[own(a, o, K) for o in O] for a in A])
np.savez(f"cxgrid{K}.npz", A=A, O=O, G=G)
P = np.angle(G); w = lambda d: (d + np.pi) % (2 * np.pi) - np.pi
V = w(P[1:, :-1] - P[:-1, :-1]) + w(P[1:, 1:] - P[1:, :-1]) + w(P[:-1, 1:] - P[1:, 1:]) + w(P[:-1, :-1] - P[:-1, 1:])
for i, j in zip(*np.where(np.abs(V) > 1)): print(f"a {A[i]:.3f}-{A[i+1]:.3f} omega {O[j]:.3f}-{O[j+1]:.3f} turn {V[i, j] / 2 / np.pi:+.0f}  (a om)^2/2 {(A[i]*O[j])**2/2:.2f}")
