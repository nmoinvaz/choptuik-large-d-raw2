import sys, math
import numpy as np
for path in sys.argv[1:]:
    d = np.loadtxt(path, delimiter=",", skiprows=1, usecols=(0, 4, 5))
    u, psi = d[:, 0], d[:, 1]
    # extrema: the slope between samples changes sign
    mid = 0.5 * (u[1:] + u[:-1]); s = np.diff(psi) / np.diff(u)
    ex = []
    for i in range(1, len(s)):
        if (s[i] > 0) != (s[i - 1] > 0) and abs(psi[i]) > 0.05:
            ex.append((mid[i - 1] - s[i - 1] * (mid[i] - mid[i - 1]) / (s[i] - s[i - 1]), psi[i]))
    z = []
    for i in range(1, len(psi)):
        if (psi[i] > 0) != (psi[i - 1] > 0) and u[i] > 2:
            z.append(u[i - 1] - psi[i - 1] * (u[i] - u[i - 1]) / (psi[i] - psi[i - 1]))
    print(path)
    for name, seq in (("zeros", z), ("extrema", [e[0] for e in ex])):
        gap = np.diff(seq)
        print(" ", name, len(seq), " ".join(f"{v:.6f}" for v in seq))
        print("   Delta", " ".join(f"{v:.4f}" for v in 2 * np.log(gap[:-1] / gap[1:])))
    print("  values at extrema", " ".join(f"{e[1]:+.4f}" for e in ex))
