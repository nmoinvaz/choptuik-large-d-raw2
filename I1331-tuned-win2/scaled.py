import json, numpy as np
d = np.load("st/s1_K256.npz")
for f in (0.95, 1.05):
    s = d["s"] * f
    np.savez(f"scan/scaled_{f}.npz", s=s, meta=d["meta"])
