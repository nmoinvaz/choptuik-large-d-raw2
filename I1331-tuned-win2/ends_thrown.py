import glob, json
import numpy as np
for d in ("s1_K512_a", "s1_K1024_a"):
    files = glob.glob(f"bis/{d}/*.npz")
    bad = []
    for f in files:
        with np.load(f, allow_pickle=True) as z:
            m, h = json.loads(str(z["meta"])), z["hist"]
        edge = h[:, 4]
        if not (np.all(np.isfinite(edge)) and np.all(edge >= 0) and np.all(np.diff(edge) <= 0)):
            bad.append(f)
    print(f"{d}: {len(files)} runs, end thrown in {len(bad)} {bad[:3]}")
