# the runs of solution 2's stopped bisection that were ended by a cell up to the end at 0.5
import json, glob, numpy as np
for f in sorted(glob.glob("bis/s2_K512_a/run_*.npz")):
    m = json.loads(str(np.load(f)["meta"]))
    if m["end_mu"] >= 0.5 and m["end_mu_at"] <= 1:
        print(repr(m["p"]), m["outcome"], f"{m['end_mu']:.4f} at {m['end_mu_at']:.3f}")
b = json.load(open("bis/s1_K512_a_oldtest/bisect.json"))
bh = sorted([v[0] for v in b["runs"] if v[1] == "bh"])
print("solution 1 bh", len(bh), "lo", repr(b["lo"]), "least", repr(bh[0]))
