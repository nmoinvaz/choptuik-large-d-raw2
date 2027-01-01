import sys, time, numpy as np
sys.path.insert(0, "/home/nathan/Source/out-decay1/ev")
from c4 import run
lo, hi, dx, n = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
for i in range(n):
    m = 0.5 * (lo + hi); t0 = time.time()
    o = run(m, dx=dx, t_end=30.0, central_dt=1e-3)
    bh = o["status"] > 0
    if bh: hi = m
    else: lo = m
    print(i, repr(m), "BH" if bh else "disp", round(o["t"], 6), len(o["central"]), round(time.time() - t0, 1), flush=True)
print(repr(lo), repr(hi))
