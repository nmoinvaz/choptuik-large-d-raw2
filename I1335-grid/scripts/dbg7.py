import sys; path=sys.argv[1]; sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g, time
for Nx,M in ((12,16),(12,24),(12,32),(12,40),(12,48)):
    t=time.time(); B,S=g.case(path,1,Nx,M,'even'); A=g.pencil(S); v0=g.translation_vector(S)
    w,V=g.eig_shift(S,A,[1.0+0.05j],nev=10); k=np.argmin(abs(w-1)); print(Nx,M,S.N,'nearest to 1:',w[k], 'secs',round(time.time()-t),flush=True)
