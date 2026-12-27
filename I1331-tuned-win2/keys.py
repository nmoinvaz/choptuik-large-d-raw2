import json, glob
import numpy as np
for d in ("s1_K512_a", "s1_K1024_a"):
    B = json.load(open(f"bis/{d}/bisect.json"))
    with np.load(f"bis/{d}/run_{B['runs'][0][0]!r}.npz", allow_pickle=True) as z:
        m = json.loads(str(z["meta"]))
    print(d, len(B["runs"]), sorted(m))
