import numpy as np
a, b = (np.load(f"measure/{n}.npz") for n in ("poke_off_K512", "poke_on_K512"))
for i in range(4):
    t, r, sa, sb = float(a[f"at{i}_t"]), a[f"at{i}_r"], a[f"at{i}_s"], b[f"at{i}_s"]
    n = min(len(r), len(b[f"at{i}_r"]))
    size = max(np.abs(sa[2][:n]).max(), np.abs(sa[4][:n]).max())
    d = np.maximum(np.abs((sb[2][:n] - sa[2][:n]) + (sb[3][:n] - sa[3][:n])),
                   np.abs((sb[4][:n] - sa[4][:n]) + (sb[5][:n] - sa[5][:n]))) / size
    edges = [0, n // 4, n // 2, 3 * n // 4, n - 64, n - 32, n - 16, n - 8, n]
    print(f"t {t:.3f} cells {n}: largest change in cells " + ", ".join(f"{u}-{v - 1} {d[u:v].max():.1e}" for u, v in zip(edges, edges[1:])))
