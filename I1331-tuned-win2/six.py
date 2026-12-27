import json, glob
import numpy as np
for f in sorted(glob.glob("measure/bh_s*.npz")):
    m = json.loads(str(np.load(f)["meta"]))
    print(f[8:-4], f"p {m['p']!r} {m['outcome']} {m['why']}: 0.5 first at t {m['crossed']:.6f}, {m['crossed_depth']} cells inside the end; "
          f"least after it {m['back']:.4f}; largest {m['max_mu']:.4f}; t {m['t_end']:.6f}; halt {m['halt']}")
