import sys, json, glob, numpy as np
# a run of the old rule can differ only if it was called dispersed without M having fallen under a tenth of its peak
other = []
n = 0
for f in glob.glob(sys.argv[1] + "/run_*.npz"):
    d = np.load(f)
    m = json.loads(str(d["meta"]))
    n += 1
    t, M, mu, rmu, end, s, peak = d["hist"][-1]
    if m["outcome"] == "disperse" and M / peak >= 0.1:
        other.append((m["p"], mu, M / peak, end))
print(sys.argv[1], "runs", n, "dispersed without the fall:", len(other), other[:8])
