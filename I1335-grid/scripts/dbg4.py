import sys; sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
for D in (6.0,12.0,30.0):
  for Nx,M in ((8,2),(12,2)):
    for l,par in ((2,'odd'),(2,'even')):
        nd=g.Nodes(Nx); B=g.BgG(nd,flat=True,n=D-2.0,w=1.0,Nt=16); S=g.GSys(B,l,M,par); A=g.pencil(S); U=g.unused_blocks(S)
        w,V=g.eig_dense(S,A); idx=np.argsort(-w.real)
        out=[]
        for k in idx:
            if abs(w[k].imag)<1e-4 and -9<w[k].real<0.5:
                c=g.constraint_residuals(S,U,w[k],V[:,k]); out.append((round(w[k].real,5), float('%.0e'%max(c.values()))))
        print(D,Nx,M,l,par,out[:10])
