import sys,numpy as np
sys.path.insert(0,'/home/nathan/Source/out-cascade/in/flow')
from ext import *
b=Sol(sys.argv[1]); S=b.S; q=b.h/S
# one-piece half period map on piece 0's grid
Zs=[]
for j in range(S):
    f=b.f[j]; y,st=f.evolve(b.H[j],q,1e-9); Z=f.evolve(b.H[j],0,steps=st,tangent=True); k=(j+1)%S; I=imat(f,b.f[k]); Zs.append(I@Z[:,1:]*(1 if k else -1))
M=np.eye(b.f[0].M)
for Z in Zs: M=Z@M
w,V=np.linalg.eig(M); o=np.argsort(-abs(w)); w=w[o]; V=V[:,o]
f0=b.f[0]; H0=b.H[0]
v_s=f0.rhs(H0); v_x=f0.X*(f0.DX@H0)
c=np.linalg.solve(V,v_x.astype(complex)); cs=np.linalg.solve(V,v_s.astype(complex))
print('rates',' '.join('%.3f'%(np.log(abs(x))/b.h) for x in w[:8]))
print('X dH/dX coeffs |c|:',' '.join('%.2e'%abs(x) for x in c[:8]))
print('dH/ds coeffs   |c|:',' '.join('%.2e'%abs(x) for x in cs[:8]))
