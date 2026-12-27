import sys, json, numpy as np
for f in sys.argv[1:]:
    d = np.load(f)
    h = d["hist"]
    m = json.loads(str(d["meta"]))
    print(f, m["outcome"], "zeros", " ".join(f"{z:.5f}" for z in d["zeros"]))
    for q in list(range(0, len(h), max(1, len(h) // 24))) + [len(h) - 1]:
        t, M, mu, rmu, end, s, peak = h[q]
        print(f"   t {t:.5f} M/peak {M/peak:.3f} M*(0.747-t) {M*(0.747-t):8.3f} mu {mu:.3f} at {rmu:.4f} end {end:.4f} s {s:.2e}")
