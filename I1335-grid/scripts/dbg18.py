import sys; path=sys.argv[1]; Nx=int(sys.argv[2]); M=int(sys.argv[3]); sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv'); sys.path.insert(0,'/tmp')
import numpy as np, mode_scalar_grid as g, time, ldref
B,S=g.case(path,1,Nx,M,'even'); A=g.pencil(S); v0=g.translation_vector(S)
rs=np.abs(A[0]).max(1); A=[a/rs[:,None] for a in A]
t=time.time()
for lam0 in (1.0, 1.05, 0.95):
    lam,v=ldref.newton_eig(A[0],A[1],A[2],lam0,v0,v0.conj()/np.linalg.norm(v0)**2); print('start',lam0,'->',lam, 'secs',round(time.time()-t),flush=True)
