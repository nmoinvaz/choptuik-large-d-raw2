import sys; sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g, scipy.linalg as sl
D=float(sys.argv[1]) if len(sys.argv)>1 else 30.0
for D in (6.0,30.0,66.0):
  for Nx in (4,5,6,7,8,10):
    l,par,M=2,'odd',0
    nd=g.Nodes(Nx); B=g.BgG(nd,flat=True,n=D-2.0,w=1.0,Nt=16); S=g.GSys(B,l,M,par)
    bl=S.eq('W','B',float(l)); o0,o1=S.cols['chi'][:2]
    A0,A1,A2=(bl[k][:,o0:o1] for k in (0,1,2)); n=A0.shape[0]
    Gm=np.block([[-A1,-A0],[np.eye(n),np.zeros((n,n))]]); Bm=np.block([[A2,np.zeros((n,n))],[np.zeros((n,n)),np.eye(n)]])
    # scale
    rs=np.maximum(abs(Gm).max(1),abs(Bm).max(1)); Gs=Gm/rs[:,None]; Bs=Bm/rs[:,None]; cs=np.maximum(abs(Gs).max(0),abs(Bs).max(0)); Gs/=cs; Bs/=cs
    w=sl.eig(Gs,Bs,right=False); w=w[np.isfinite(w)]; w=w[np.argsort(abs(w+2.5))]
    print(D,Nx,[round(float(z.real),5) for z in w[:5] if abs(z.imag)<1e-3])
