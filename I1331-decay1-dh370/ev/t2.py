import sys, numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/decay1/solver/matter")
from ell_collapse import run
o=run(0.3, n=2, l=0, dx=2e-3, t_end=15.0, central_dt=1e-2, disp_tmin=7, disp_frac=0.1)
c=np.array(o["central"]); print(c.shape, c[:3], c[-3:], np.isnan(c).sum())
