"""Levenberg-Marquardt (QR of the damped system) for the full problem on a grid past the cone"""
import pickle,sys,numpy as np,time,scipy.linalg as sl
from ext import extend; from sig import matrix,tail; from bvpx import *
f,out,grid,tmax=sys.argv[1:5]; q=pickle.load(open(f,'rb')); K,N,b,xm=grid.split(','); K,N,b,xm=int(K),int(N),float(b),float(xm); shift=float(sys.argv[5]) if len(sys.argv)>5 else 0.
B,U,u,D,e=extend(q,K,N,b,xm); d=N+2; st=B.st; E=np.ones(d); E[:-1]=-1; w=2*np.arctanh(1/np.sqrt(q[0]+1)); print('fit %.0e'%e)
if abs(u[0,0])>1e-9:
    t=np.linspace(0,1,801)[:-1]; v=B.eval(U,u,D,t)[:,0]; i=np.where(v[:-1]*v[1:]<=0)[0][0]; t1=t[i]+(t[i+1]-t[i])*v[i]/(v[i]-v[i+1])
    def at(x): y=x+t1; m=y>=1; X=B.eval(U,u,D,np.where(m,y-1,y)); X[m]*=E; return X
    U,u=at(B.tn),at(B.kn[:-1])
D+=shift
def stages(U,u,D):
    T=D/2
    for _ in range(8):
        G,J=B.G(U);G3=G.reshape(K,st,d);J4=J.reshape(K,st,d,d);r1=u[:,None,:]+T*B.h[:,None,None]*np.einsum('ij,kjd->kid',B.a,G3)-U.reshape(K,st,d); m=np.abs(r1).max()
        if not np.isfinite(m) or m>1e3: return None
        if m<3e-14: break
        M=-np.einsum('k,ij,kjab->kiajb',T*B.h,B.a,J4,optimize=True).reshape(K,st*d,st*d);M[:,np.arange(st*d),np.arange(st*d)]+=1; U=U+np.linalg.solve(M,r1.reshape(K,-1)[:,:,None])[:,:,0].reshape(U.shape)
        if m<1e-9: break
    G,_=B.G(U,jac=False); un=np.vstack([u[1:],(E*u[0])[None]]); return U,np.r_[(u+T*B.h[:,None]*np.einsum('j,kjd->kd',B.w,G.reshape(K,st,d))-un).ravel(),u[0,0]]
FIX=len(sys.argv)>6 and sys.argv[6]=='fix'
R=stages(U,u,D); U,r=R; c=np.linalg.norm(r); mu=1e-4; t0=time.time(); print('start |r| %.2e D %.6f'%(c,D),flush=True); it=0; n_=K*d+1; stall=0
while time.time()-t0<float(tmax):
    A=matrix(B,U,u,D); ok=False
    if FIX: A[:,-1]=0
    for tr in range(6):
        Q,Rr=sl.qr(np.vstack([A,mu*np.eye(n_)]),mode='economic',overwrite_a=True,check_finite=False); dz=-sl.solve_triangular(Rr,Q[:n_].T@r,check_finite=False); du=dz[:-1].reshape(K,d)
        if np.abs(du).max()<.3:
            R=stages(U.copy(),u+du,D+dz[-1])
            if R is not None and np.linalg.norm(R[1])<c: ok=True; break
        mu*=6
    if not ok: print('no better step'); break
    U,r=R; u=u+du; D+=dz[-1]; c0=c; c=np.linalg.norm(r); it+=1; mu=max(mu/10,1e-15); ob=B.obs(U,u,D)
    print('%d |r| %.2e D %.8f mu %.0e 100(W/w-1) %+.5f maxF %.4f step %.1e t %.0f'%(it,c,D,mu,100*(ob['W']/w-1),np.abs(ob['F']).max(),np.abs(du).max(),time.time()-t0),flush=True); pickle.dump((q[0],K,N,b,5,(U,u,D),xm),open(out,'wb'))
    stall=stall+1 if c>.5*c0 else 0
    if c<2e-13 or stall>=5: break
sv=sl.svdvals(matrix(B,U,u,D),overwrite_a=True,check_finite=False); tl=tail(B,u); print('END',grid,'D %.8f 100(W/w-1) %+.5f |r| %.1e sv %s tail %.1e ratio %.1e'%(D,100*(ob['W']/w-1),c,['%.1e'%x for x in sv[-3:]],tl,tl/sv[-1]),flush=True)
