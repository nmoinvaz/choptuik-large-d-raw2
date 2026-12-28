import sys; sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g, scipy.linalg as sl
Nx,M,l,D,par=10,0,2,200,'odd'
nd=g.Nodes(Nx); B=g.BgG(nd,flat=True,n=D-2.0,w=1.0,Nt=16); S=g.GSys(B,l,M,par)
bl=S.eq('W','B',float(l)); print({k:v.shape for k,v in bl.items()}, S.mset)
o0,o1=S.cols['chi'][:2]
A0=bl[0][:,o0:o1]; A1=bl[1][:,o0:o1]; A2=bl[2][:,o0:o1]
print(np.round(A2.real[:3,:4],4)); print(np.round(A1.real[:3,:4],4))
# lam^2 A2 + lam A1 + A0 = 0: companion
n=A0.shape[0]; Gm=np.block([[ -A1,-A0],[np.eye(n),np.zeros((n,n))]]); Bm=np.block([[A2,np.zeros((n,n))],[np.zeros((n,n)),np.eye(n)]])
w=sl.eig(Gm,Bm,right=False); w=w[np.isfinite(w)]; print(np.round(w[np.argsort(-w.real)][:12],5))
one=np.ones(n)
for lam in (-2.0,-3.0):
    f=nd.s**((lam+2)*-1) if False else None
r=(4.0*A2+(-2.0)*A1+A0)  # placeholder
lam=-2.0; print('res const f at lam=-2:', np.abs(lam**2*A2@one+lam*A1@one+A0@one).max())
# lam=-3: chi = r^2 * t^{-1}... solution (-t)^-1 r^2 ... = x^2 e^{-3 tau}*(-t)^... let f = c0 + c1 s with x^l f e^{lam tau}: try solve nullspace
lam=-3.0; Mx=lam**2*A2+lam*A1+A0; u,sv,vh=np.linalg.svd(Mx); print('sv at -3',sv[-3:]); lam=-2.0; Mx=lam**2*A2+lam*A1+A0; u,sv,vh=np.linalg.svd(Mx); print('sv at -2',sv[-3:]); print(vh[-1].real/vh[-1].real[0])
print('A0 const row sums',np.round((A0@one).real,4)); print('A1 const',np.round((A1@one).real,4))
print('closest to -2,-3,-4:',[ (round(abs(w-t).min(),8)) for t in (-2,-3,-4,-5)])
print(np.round(np.sort_complex(w),3))
z=np.concatenate([-2*one,one]); print('companion residual', np.abs(Gm@z-(-2)*(Bm@z)).max())
print(Gm.dtype, A1.dtype, np.abs(A1.imag).max())
ww=np.linalg.eigvals(np.linalg.solve(Bm,Gm)); print(np.sort_complex(np.round(ww,3))[-10:])
sg=-2.3
Kx=np.linalg.solve(Gm-sg*Bm,Bm); mu=np.linalg.eigvals(Kx); ww=sg+1/mu; ww=ww[np.argsort(abs(ww-sg))]; print('shift-invert near -2.3:',np.round(ww[:8],6))
print('cond G',np.linalg.cond(Gm),'cond M(-2.3)',np.linalg.cond(Gm-sg*Bm))
lam=-2.3; Mx=lam**2*A2+lam*A1+A0; print('sv M(-2.3)',np.array2string(np.linalg.svd(Mx,compute_uv=False),precision=2))
print('rows norms',np.array2string(np.abs(A1).max(1),precision=1)); print('x',np.round(nd.x,3))
print(np.array2string(A2.real,precision=2)[:300])
print('--- nullvectors')
for lam in (-2.3,0.7,5.0):
    Mx=lam**2*A2+lam*A1+A0; u,sv,vh=np.linalg.svd(Mx); v=vh[-1].conj(); v=v/v[0]
    print(lam, sv[-2:], np.array2string(v.real,precision=3), ' left:',np.array2string((u[:,-1]/u[0,-1]).real,precision=3))
