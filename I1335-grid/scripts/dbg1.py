import sys; sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
Nx,M,l,D,par=14,4,2,200,'odd'
nd=g.Nodes(Nx); B=g.BgG(nd,flat=True,n=D-2.0,w=1.0,Nt=16); S=g.GSys(B,l,M,par); A=g.pencil(S); U=g.unused_blocks(S)
w,V=g.eig_dense(S,A)
idx=np.argsort(-w.real)
print(S.N,len(w))
for k in idx[:14]:
    print(np.round(w[k],5), {a:float('%.1e'%b) for a,b in g.constraint_residuals(S,U,w[k],V[:,k]).items()})
print('--- window')
sel=[k for k in idx if abs(w[k])<12 and abs(w[k].imag)<1.5]
for k in sel:
    c=g.constraint_residuals(S,U,w[k],V[:,k]); print(np.round(w[k],5), {a:float('%.0e'%b) for a,b in c.items()})
