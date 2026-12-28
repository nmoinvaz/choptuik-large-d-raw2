import sys; path=sys.argv[1]; l=int(sys.argv[2]); Nx=int(sys.argv[3]); M=int(sys.argv[4]); sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
B,S=g.case(path,l,Nx,M,'even'); A=g.pencil(S)
rs=np.maximum(np.abs(A[0]).max(1),np.abs(A[1]).max(1))
for lam in (0.3,-1.7+0.5j,-0.05):
    M1=(A[0]+lam*A[1]+lam**2*A[2])/rs[:,None]; sv=np.linalg.svd(M1,compute_uv=False); print(l,Nx,M,lam,'sv small',np.array2string(sv[-5:],precision=1),'max',sv[0])
