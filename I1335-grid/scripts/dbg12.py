import sys; path=sys.argv[1]; Nx=int(sys.argv[2]); M=int(sys.argv[3]); sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
B,S=g.case(path,1,Nx,M,'even'); A=g.pencil(S); v0=g.translation_vector(S)
rs=np.maximum(np.abs(A[0]).max(1),np.abs(A[1]).max(1)); 
for lam in (0.9,0.95,0.98,0.99,1.0,1.01,1.02,1.05,1.1):
    M1=(A[0]+lam*A[1]+lam**2*A[2])/rs[:,None]; sv=np.linalg.svd(M1,compute_uv=False)
    print(lam,'smallest sv',np.array2string(sv[-3:],precision=1), 'res v0 %.1e'%(np.linalg.norm(M1@v0)/np.linalg.norm(v0)))
