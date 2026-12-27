"""bins.py REF.npz TEST.npz ...: at each kept time, the largest difference of X and Pt from the reference by the number of
cells from the test's end, and at the centre (inside a fifth of the test's end)."""
import os
import sys
import numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt

R = nt.kept(sys.argv[1])
BINS = ((32, 63), (64, 127), (128, 255), (256, 511), (512, 10**9))
for path in sys.argv[2:]:
    T = nt.kept(path)
    print(os.path.basename(path), "  cells from the end:", " ".join(f"{lo}+" for lo, _ in BINS), " centre")
    for t in sorted(set(R) & set(T)):
        depth, r, field, _, _ = nt.against(R[t], T[t])
        end = T[t][0][T[t][3] - 1]
        row = [field[(depth >= lo) & (depth <= hi)] for lo, hi in BINS] + [field[r <= 0.2 * end]]
        print(f"   t {t:.3f}  " + " ".join(f"{v.max():8.1e}" if v.size else "       -" for v in row))
