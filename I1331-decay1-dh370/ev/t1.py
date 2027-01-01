import sys, time, numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/decay1/solver/matter")
from ell_collapse import run
for A in [0.2,0.3]:
    t0=time.time(); o=run(A, n=2, l=0, dx=2e-3, t_end=15.0, central_dt=1e-2, disp_tmin=7, disp_frac=0.1)
    print(A, o["status"], o["t"], o["peak"], len(o["central"]), round(time.time()-t0,1), flush=True)
