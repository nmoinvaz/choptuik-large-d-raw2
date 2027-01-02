"""largest coefficient near power j of a state, every 200 powers, and of the top 4 of 49 harmonics over all powers"""
import sys, numpy as np
for p in sys.argv[1:]:
    with open(p) as f:
        M, J, a = f.readline().split(); M, J = int(M), int(J); f.readline()
        v = np.abs(np.array(f.read().split(), dtype=float)).reshape(J + 1, 2, (M + 1) // 2, 2)
    m = v.max(axis=(1, 2, 3)); h = v.max(axis=(0, 1, 3))
    print(p.split("/")[-1], " ".join(f"{j}:{m[j - 20:j + 1].max():.0e}" for j in range(200, J + 1, 200)), "| harmonics", " ".join(f"{k}:{h[k]:.0e}" for k in (0, 8, 16, 24, 32, 40, 44, len(h) - 1)))
