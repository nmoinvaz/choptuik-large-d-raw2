import glob, json, sys
import numpy as np
folder = sys.argv[1]
ms = []
for f in glob.glob(folder + "/run_*.npz"):
    with np.load(f, allow_pickle=True) as z:
        ms.append(json.loads(str(z["meta"])))
ms.sort(key=lambda m: m["p"])
side = ["no deep collapse" if m["outcome"] == "disperse" else m["outcome"] for m in ms]
changes = sum(a != b for a, b in zip(side, side[1:]))
crossed = sum(m.get("shallow") is not None for m in ms)
both = sum(m.get("shallow") is not None and m["outcome"] == "bh" for m in ms)
print(f"{folder}: {len(ms)} runs, labels " + ", ".join(f"{v} {side.count(v)}" for v in sorted(set(side)))
      + f"; {changes} change of label along p; {crossed} crossed shallow, {both} of them black hole")
