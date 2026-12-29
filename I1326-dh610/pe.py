import sys, time
J=int(sys.argv[1]); M=int(sys.argv[2]); scale=float(sys.argv[3]); L0=float(sys.argv[4]); sys.argv=["x"]
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath')
import numpy as np, scipy.linalg as sl
import mode_reaction as R
path='/home/nathan/Source/out-fintones/states/s2_D18.058_M33_J200_a0.08.txt'
rx=R.RX(path,J,M,D='18.058'); print('s',rx.s)
t=time.time(); l0=L0
N0=rx.parts(l0,scale)['N']; h=1e-4
d=(rx.parts(l0+h,scale)['N']-rx.parts(l0-h,scale)['N'])/(2*h)
ev=sl.eigvals(N0,-d); ev=ev[np.isfinite(ev)]
ev=ev[np.argsort(abs(ev))][:14]
print(time.time()-t); print(np.round(l0+ev,5))
