import os, sys
lo, hi, d = 0.00018611251768261333, 0.00018611254559077804, "bis/s2_K1024_a_E1e-5"
for p in sorted({lo + (hi - lo) * k / 12 for k in range(1, 12)} - {lo, hi}):
    if not os.path.exists(f"{d}/run_{p!r}.npz"):
        print(repr(p))
