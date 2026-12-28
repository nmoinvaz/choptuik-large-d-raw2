import sys; path=sys.argv[1]; Nx=int(sys.argv[2]); M=int(sys.argv[3]); sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g, scipy.linalg as sl
B,S=g.case(path,1,Nx,M,'even'); A=g.pencil(S); v0=g.translation_vector(S)
M1=A[0]+A[1]+A[2]; u,sv,vh=np.linalg.svd(M1); print('smallest sv of M(1):',sv[-5:], 'norm',sv[0])
w=np.linalg.norm(M1@v0)/np.linalg.norm(v0); print('|M(1) v0|/|v0|',w)
print('right sv vec overlap with v0:', abs(vh[-1].conj()@v0)/np.linalg.norm(v0))
w,V=g.eig_shift(S,A,[1.0+0.01j],nev=12); idx=np.argsort(abs(w-1)); print(np.round(w[idx][:12],6))
