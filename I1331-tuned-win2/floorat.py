"""floorat.py A.npz B.npz: at each kept time, the largest difference of X and Pt at cells 32 or more inside A's end, over
the field's size, and where it sits; also over the cells 64 or more inside."""
import sys
import numpy as np
a, b = np.load(sys.argv[1]), np.load(sys.argv[2])
i = 0
while f"t{i}" in a.files and f"t{i}" in b.files:
    inside = int(a[f"in{i}"])
    n = inside - 32
    sa, sb, r = a[f"s{i}"][:, :n], b[f"s{i}"][:, :n], a[f"r{i}"][:n]
    assert np.array_equal(r, b[f"r{i}"][:n]), "grids differ"
    size = max(np.abs(a[f"s{i}"][2, :inside]).max(), np.abs(a[f"s{i}"][4, :inside]).max())
    d = np.maximum(*(np.abs((sb[j] - sa[j]) + (sb[j + 1] - sa[j + 1])) for j in (2, 4))) / size
    k = int(d.argmax())
    print(f"t {float(a[f't{i}']):.3f}: largest {d[k]:.2e}, {inside - 1 - k} cells inside the end, r/end {r[k] / a[f"r{i}"][inside - 1]:.3f}; "
          f"64 or more inside: {d[:inside - 64].max():.2e}")
    i += 1
