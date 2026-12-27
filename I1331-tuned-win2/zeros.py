import json, sys
import numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt
for f in sys.argv[1:]:
    with np.load(f) as d:
        m, z = json.loads(str(d["meta"])), d["zeros"]
    print(f"p {m['p']!r} {m['outcome']}: zeros", " ".join(f"{v:.5f}" for v in z), "| half echoes",
          " ".join(f"{v:.4f}" for v in nt.half_periods(z)))
