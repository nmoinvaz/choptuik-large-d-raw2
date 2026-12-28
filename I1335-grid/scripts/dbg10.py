import sys; path=sys.argv[1]; Nx=int(sys.argv[2]); M=int(sys.argv[3]); sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
B,S=g.case(path,1,Nx,M,'even'); A=g.pencil(S)
w,V=g.eig_dense(S,A)
print(S.N,len(w))
sel=[k for k in np.argsort(-w.real) if abs(w[k])<6]
print('eigenvalues |lam|<6:',len(sel))
for k in sel[:40]: print(np.round(w[k],4),end='  ')
print()
