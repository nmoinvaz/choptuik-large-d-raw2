import sys; path=sys.argv[1]; Nx=int(sys.argv[2]); M=int(sys.argv[3]); sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g, time
B,S=g.case(path,1,Nx,M,'even'); A=g.pencil(S); U=g.unused_blocks(S); t=time.time()
w,V=g.eig_dense(S,A); print(S.N,len(w),'dense secs',round(time.time()-t))
good=[]
for k in np.argsort(-w.real):
    if w[k].real<-3 or abs(w[k].imag)>1.8*B.w: continue
    c=g.constraint_residuals(S,U,w[k],V[:,k]); good.append((w[k],max(c.values())))
print('|Im|<=1.8 omega, Re>-3:',len(good), ' omega',B.w)
for z,c in good[:30]: print(np.round(z,4), '%.0e'%c)
