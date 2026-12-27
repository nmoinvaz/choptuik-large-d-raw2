# who ended each run: a cell of the margin beyond the end (end_mu_at > 1) or a cell inside it
import sys, json, glob, numpy as np
for D in sys.argv[1:]:
    n = {}
    for f in glob.glob(D + "/run_*.npz"):
        m = json.loads(str(np.load(f)["meta"]))
        d = np.load(f)
        t, M, mu, rmu, end, s, peak = d["hist"][-1]
        who = "margin" if m.get("end_mu_at", 0) > 1 and m.get("end_mu", 0) >= 0.5 else "inside" if m.get("end_mu", 0) >= 0.5 else "no horizon"
        key = (m["outcome"], who, "M fallen" if M / peak < 0.1 else "M not fallen")
        n[key] = n.get(key, 0) + 1
    print(D, sum(n.values()), "runs")
    for k in sorted(n):
        print("  ", *k, n[k], sep="  ")
