import json, sys
import numpy as np
d = sys.argv[1]
print("p, label, M/max at the end, least M/max after the largest M, looks since the largest, share of them with M falling, "
      "M/max 3/4 and 7/8 of the way from the peak to the end")
for p in (0.0001875000000000001, 0.00018750000000000017, 0.00019444444444444462, 0.0002500000000000002, 0.0005000000000000004,
          0.0010000000000000009, 0.002, 0.004, 0.006, 0.008):
    try:
        z = np.load(f"{d}/run_{p!r}.npz")
    except FileNotFoundError:
        continue
    h = z["hist"]
    h = h[np.isfinite(h[:, 1])]
    M = h[:, 1]
    k = int(M.argmax())
    a = M[k:] / M[k]
    q = lambda f: a[int(f * (len(a) - 1))]
    print(f"{p!r:24s} {json.loads(str(z['meta']))['outcome']:17s} {a[-1]:.3f} {a.min():.3f} {len(a) - 1:6d} "
          f"{np.mean(np.diff(a) < 0) if len(a) > 1 else 0:.2f} {q(.75):.3f} {q(.875):.3f}")
