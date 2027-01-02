"""singular values, tail, and the Newton step that each weak direction asks for"""
import pickle,sys,numpy as np,scipy.linalg as sl
from sig import matrix,tail; from bvpx import *
for f in sys.argv[1:]:
    q=pickle.load(open(f,'rb')); n,K,N,b=q[:4]; B=BVP(n,K,N,b,xm=q[6]); U,u,D=q[5]; d=N+2; st=5; E=np.ones(d);E[:-1]=-1; T=D/2
    for _ in range(3):
        G,J=B.G(U);J4=J.reshape(K,st,d,d);r1=u[:,None,:]+T*B.h[:,None,None]*np.einsum('ij,kjd->kid',B.a,G.reshape(K,st,d))-U.reshape(K,st,d); m=np.abs(r1).max()
        M=-np.einsum('k,ij,kjab->kiajb',T*B.h,B.a,J4,optimize=True).reshape(K,st*d,st*d);M[:,np.arange(st*d),np.arange(st*d)]+=1;U=U+np.linalg.solve(M,r1.reshape(K,-1)[:,:,None])[:,:,0].reshape(U.shape)
    G,_=B.G(U,jac=False);un=np.vstack([u[1:],(E*u[0])[None]]);r=np.r_[(u+T*B.h[:,None]*np.einsum('j,kjd->kd',B.w,G.reshape(K,st,d))-un).ravel(),u[0,0]]
    Us,s,Vt=sl.svd(matrix(B,U,u,D),overwrite_a=True,check_finite=False); tl=tail(B,u); c=-(Us.T@r)/s
    print(f,K,N,b,q[6],'D %.8f stage res %.0e |r| %.1e tail %.1e ratio %.1e'%(D,m,np.linalg.norm(r),tl,tl/s[-1])); print('   weakest',['%.1e'%x for x in s[-8:]]); print('   step asked (2-norm)',['%.1e'%x for x in c[-8:]],'their change of Delta',['%.1e'%x for x in (c*Vt[:,-1])[-8:]],'max|v|',['%.1e'%np.abs(v[:-1]).max() for v in Vt[-8:]]); print('   number of sv below 1e-10, 1e-9, 1e-8:',(s<1e-10).sum(),(s<1e-9).sum(),(s<1e-8).sum(),flush=True)
