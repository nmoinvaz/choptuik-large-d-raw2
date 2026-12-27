import glob, sys
import numpy as np
for d in sys.argv[1:]:
    files = glob.glob(f"{d}/*.npz")
    tripped, least = [], 1e9
    for f in files:
        with np.load(f) as z:
            t = z["hist"][:, 0]
        if len(t) > 500:
            gain = np.nanmin(t[500:] - t[:-500])
            least = min(least, gain)
            if gain < 1e-9:
                tripped.append(f)
    print(f"{d}: {len(files)} runs, the stop would have ended {len(tripped)}; least gain in 500 looks {least:.2e}")
