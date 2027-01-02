"""compare.py A.npz B.npz [--mutate=scale]: the top 40 coefficients Y_j0 of two held solves of one shape.

Exits 0 if they agree to 1e-3 (relative), 1 if not.  --mutate=scale multiplies B by 1.01 and must exit 1."""
import sys
import numpy as np

files = [a for a in sys.argv[1:] if not a.startswith("--")]
A, B = (np.load(f) for f in files)
YA, YB = A["Y"], B["Y"]
if "--mutate=scale" in sys.argv:
    YB = YB * 1.01
J = min(len(YA), len(YB)) - 2
j = np.arange(J - 40, J)
rel = np.abs(np.abs(YB[j + 1, 0]) / np.abs(YA[j + 1, 0]) - 1)
print("J %d j %d to %d: a %.10g and %.10g (relative %.1e); largest relative difference of |Y_j0| %.1e; log10|Y_j0| at the top %.2f"
      % (J, j[0], j[-1], float(A["a"]), float(B["a"]), abs(float(B["a"]) / float(A["a"]) - 1), rel.max(),
         np.log10(abs(YA[J, 0]))))
sys.exit(0 if rel.max() < 1e-3 else 1)
