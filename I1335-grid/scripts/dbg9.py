import sys; path=sys.argv[1]; sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
for Nx,M in ((8,12),(10,12),(12,12),(14,12),(16,12),(18,12)):
    B,S=g.case(path,1,Nx,M,'even'); A=g.pencil(S); v0=g.translation_vector(S)
    M1=A[0]+A[1]+A[2]
    # row scaling
    rs=np.abs(M1).max(1); M1s=M1/rs[:,None]
    u,sv,vh=np.linalg.svd(M1s); 
    c=abs(vh[-1].conj()@v0)/np.linalg.norm(v0); 
    # best overlap with span of 3 smallest
    P=vh[-3:].conj(); proj=np.linalg.norm(P@v0)/np.linalg.norm(v0)
    print(Nx,M,'sv smallest 4 (row-scaled):',np.array2string(sv[-4:],precision=1),'overlap v0 with null:',round(c,3),'with 3 smallest:',round(proj,3),'res',np.linalg.norm(M1s@v0)/np.linalg.norm(v0),flush=True)
