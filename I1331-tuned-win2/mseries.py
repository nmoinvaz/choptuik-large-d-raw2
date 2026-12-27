import json, sys
import numpy as np
d = sys.argv[1]
for p in (0.00018692129629629647, 0.00018750000000000017, 0.00019444444444444462, 0.0010000000000000009, 0.008):
    z = np.load(f"{d}/run_{p!r}.npz")
    h = z["hist"]
    h = h[np.isfinite(h[:, 1])]
    n = len(h)
    idx = sorted({int(v) for v in np.linspace(0, n - 1, 16)} | {n - 9, n - 5, n - 3, n - 2})
    print(f"p {p!r}: {n} looks; t, M, end at looks")
    print("  " + "  ".join(f"{h[i, 0]:.5f}:{h[i, 1]:.3g}:{h[i, 4]:.3g}" for i in idx))
