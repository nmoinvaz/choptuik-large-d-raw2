import sys, json, glob, numpy as np
rows = []
for f in sorted(glob.glob(sys.argv[1] + "/run_*.npz")):
    d = np.load(f)
    m = json.loads(str(d["meta"]))
    t, M, mu, rmu, end, s, peak = d["hist"][-1]
    rows.append((m["p"], m["outcome"], mu, rmu / end, rmu / s, M / peak, end))
for p, o, mu, a, b, c, end in rows[:: max(1, len(rows) // 14)]:
    print(f"p {p!r:24s} {o:9s} mu {mu:.3f} at {a:.3f} end, {b:.2f} s, M/peak {c:.3f}, end {end:.2e}")
bh = [r for r in rows if r[2] >= 0.5]
print("runs", len(rows), "with mu >= 0.5:", len(bh), "of them bh", sum(r[1] == "bh" for r in bh),
      "rmu/end of bh", [round(min(r[3] for r in bh if r[1] == "bh"), 3), round(max(r[3] for r in bh if r[1] == "bh"), 3)],
      "of the others", [round(r[3], 3) for r in bh if r[1] != "bh"][:12])
