# the change of X and Pt up to the end at each kept time, over the field's size there: from the margin's change, and from
# halving the cells (the grid's error)
import sys, json, numpy as np
a, b, c = (np.load(f"measure/{n}.npz") for n in ("poke_off_K512", "poke_on_K512", "poke_off_K1024"))
out = []
for i in range(4):
    t, ra, sa = float(a[f"at{i}_t"]), a[f"at{i}_r"], a[f"at{i}_s"]
    rb, sb, rc, sc = b[f"at{i}_r"], b[f"at{i}_s"], c[f"at{i}_r"], c[f"at{i}_s"]
    step = int(round(ra[1] / rc[1]))
    n = min(len(ra), len(rb), (len(rc) - 1) // step + 1)
    assert np.allclose(ra[:n], rb[:n], rtol=1e-12) and np.allclose(ra[:n], rc[::step][:n], rtol=1e-9)
    pick = lambda s, row: s[row][:n] + s[row + 1][:n]
    size = max(np.abs(pick(sa, 2)).max(), np.abs(pick(sa, 4)).max())
    d = lambda other, st: max(np.abs((other[2][::st][:n] - sa[2][:n]) + (other[3][::st][:n] - sa[3][:n])).max(),
                              np.abs((other[4][::st][:n] - sa[4][:n]) + (other[5][::st][:n] - sa[5][:n])).max()) / size
    poke, grid = d(sb, 1), d(sc, step)
    out.append(dict(t=t, cells=n, t_poked=float(b[f"at{i}_t"]), t_fine=float(c[f"at{i}_t"]), margin=float(poke), grid=float(grid)))
    print(f"t {t:.3f}: {n} cells up to the end; margin times 1.01 changes the inside by {poke:.2e}, twice the cells by {grid:.2e}")
json.dump(out, open("measure/margin_diff.json", "w", newline="\n"), indent=1)
