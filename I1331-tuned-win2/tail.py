import sys, json, numpy as np
for f in sys.argv[1:]:
    d = np.load(f)
    m = json.loads(str(d["meta"]))
    h = d["hist"]
    print(f, m["outcome"], "p", m["p"], "crossed", m["crossed"], "back", m["back"], "halt", m["halt"])
    for t, M, mu, rmu, end, s, peak in h[-7:]:
        print(f"   t {t:.8f} 2m/r {mu:.4f} at {rmu:.5f} = {rmu/end:.4f} end (end {end:.5f})")
