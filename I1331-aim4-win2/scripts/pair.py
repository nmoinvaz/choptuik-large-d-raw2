# zero times of one run end, and what is stored at each zero
import sys, json, numpy as np
d = np.load(sys.argv[1] + "/lo.npz", allow_pickle=True)
print(sorted(d.files))
for k in sorted(d.files):
    a = d[k]
    print(k, a.shape, a.dtype, (a[:13] if a.ndim == 1 else "") if a.shape else a)
