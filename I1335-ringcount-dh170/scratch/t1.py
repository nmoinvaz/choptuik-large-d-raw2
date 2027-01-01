import sys
sys.argv=[sys.argv[0]]
sys.path.insert(0,"/home/nathan/Source/out-ringcount/scratch")
from fcont import *
M = FR.Metric(MET+"s5_3.69_G1.npz")
for g in [(0.004340521286,287.3930696),(0.004559059919,282.16),(0.0043,285.)]:
    for seg in (16,32):
        r = FR.newton(M,g,0.0,seg=seg)
        print(g,seg, None if r is None else (r["X"],r["trace"]), flush=True)
