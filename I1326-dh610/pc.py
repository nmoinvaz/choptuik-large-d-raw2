import sys, time
J=int(sys.argv[1]); M=int(sys.argv[2]); sys.argv=["x"]
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/reaction/solver/inner_conv')
import numpy as np
import mode_finite as MF
path='/home/nathan/Source/out-fintones/states/s2_D18.058_M33_J200_a0.08.txt'
st=MF.State(path,D='18.058')
rho=MF.rho_of(st,J); s=round(0.85*min(rho,1.0),4)
p=MF.Pencil(st,J,M,s)
ev=p.eigs(); ev=ev[np.isfinite(ev)]
ev=ev[(abs(ev.imag)<1.5)&(ev.real>0.5)&(ev.real<4)]
ev=ev[np.argsort(abs(ev-2.2))]
print('pencil J',J,'M',M,'s',s); print(np.round(ev[:10],5))
