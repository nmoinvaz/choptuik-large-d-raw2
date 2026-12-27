import glob, json, sys
import numpy as np
rows = []
for f in glob.glob(sys.argv[1] + "/run_*.npz"):
    with np.load(f, allow_pickle=True) as z:
        m = json.loads(str(z["meta"]))
    rows.append(m)
for m in sorted(rows, key=lambda m: m["p"]):
    print(f"{m['p']!r:24s} {m['outcome']:17s} {m['why']:12s} t {m['t_end']:.7f} deep {m['deep_mu']:.4f} max {m['max_mu']:.4f} "
          f"halt {m.get('halt')} depth {m.get('halt_depth')}")
