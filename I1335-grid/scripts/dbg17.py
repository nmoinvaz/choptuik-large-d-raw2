import sys; path=sys.argv[1]; sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g, time
for Nx,M in ((22,12),(26,12),(22,24)):
    t=time.time(); B,S=g.case(path,1,Nx,M,'even'); A=g.pencil(S); v0=g.translation_vector(S)
    A0=[a.copy() for a in A]; w,V=g.eig_shift(S,A,[1.0+0.05j],nev=16); k=np.argsort(abs(w-1))[:4]; print(Nx,M,S.N,'nearest to 1:',np.round(w[k],6),'secs',round(time.time()-t),flush=True)
    rs=np.abs(A0[0]).max(1); M1=(A0[0]+A0[1]+A0[2])/rs[:,None]; print('   sv(M(1)) smallest',np.array2string(np.linalg.svd(M1,compute_uv=False)[-4:],precision=1),flush=True)
