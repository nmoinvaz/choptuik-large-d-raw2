import sys, time, numpy as np
sys.path.insert(0, "/home/nathan/Source/out-decay1/ev")
from c4 import run
A=float(sys.argv[1]); dx=float(sys.argv[2]); Lg=float(sys.argv[3])
t0=time.time(); o=run(A, dx=dx, Lg=Lg, t_end=30.0, central_dt=1e-4)
c=o["central"]; print(A, o["status"], o["t"], len(c), round(time.time()-t0,1))
np.save(f"ev/c_{A}_{dx}_{Lg}.npy", c)
