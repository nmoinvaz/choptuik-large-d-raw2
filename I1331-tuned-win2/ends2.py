import sys, json, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt
for f in sys.argv[1:]:
    d = np.load(f)
    m = json.loads(str(d["meta"]))
    z = d["zeros"]
    print(f.split("/")[-1], {k: m[k] for k in ("p", "outcome", "why", "halt", "t_end", "max_mu", "deep_mu",
                                               "end", "zeros", "regrids")})
    print("  zeros", " ".join(f"{v:.8f}" for v in z))
    if len(z) > 2:
        print("  half-echo periods", " ".join(f"{v:.4f}" for v in nt.half_periods(z)))
