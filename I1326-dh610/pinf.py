import sys, time
J=int(sys.argv[1]); M=int(sys.argv[2]); scale=float(sys.argv[3]); L0=float(sys.argv[4]); sys.argv=["x"]
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath')
import numpy as np, scipy.linalg as sl
import mode_reaction as R
rx=R.RX('/home/nathan/Source/out-fintones/states_inf/n2.txt',J,M,D='inf'); print('s',rx.s,'e',rx.e)
l0=L0; N0=rx.parts(l0,scale)['N']; h=1e-4
d=(rx.parts(l0+h,scale)['N']-rx.parts(l0-h,scale)['N'])/(2*h)
ev=sl.eigvals(N0,-d); ev=ev[np.isfinite(ev)]
ev=ev[np.argsort(abs(ev))][:10]
print(np.round(l0+ev,5))
