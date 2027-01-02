"""damped Gauss-Newton (SVD) for the full problem in the variables u(tau_k), Delta"""
import pickle,sys,numpy as np,time,scipy.linalg as sl
from bvpx import *
f,out,grid,tmax=sys.argv[1:5]; q=pickle.load(open(f,'rb')); n=q[0]; K,N,b=grid.split(','); K,N,b=int(K),int(N),float(b); o=BVP(*q[:5]); xm=q[6] if len(q)>6 and isinstance(q[6],float) and q[6]>1 else 1.; o=BVP(*q[:5],xm=xm); B=BVP(n,K,N,b,xm=xm); U,u=B.regrid(o,*q[5][:3]); D=q[5][2]; w=2*np.arctanh(1/np.sqrt(n+1))
t=np.linspace(0,1,400,endpoint=False); 
if abs(u[0,0])>1e-6:
    v=B.eval(U,u,D,t)[:,0]; i=np.where(v[:-1]*v[1:]<=0)[0][0]; t1=t[i]+(t[i+1]-t[i])*v[i]/(v[i]-v[i+1]); E=np.ones(N+2);E[:-1]=-1
    def at(x): y=x+t1; m=y>=1; X=B.eval(U,u,D,np.where(m,y-1,y)); X[m]*=E; return X
    U,u=at(B.tn),at(B.kn[:-1])
s=B;d=N+2;st=s.st;E=np.ones(d);E[:-1]=-1
def stages(U,u,D,it=8):
    """solve the stage equations for given u, D"""
    T=D/2
    for _ in range(it):
        G,J=s.G(U);G3=G.reshape(K,st,d);J4=J.reshape(K,st,d,d);r1=u[:,None,:]+T*s.h[:,None,None]*np.einsum('ij,kjd->kid',s.a,G3)-U.reshape(K,st,d)
        M=-np.einsum('k,ij,kjab->kiajb',T*s.h,s.a,J4,optimize=True).reshape(K,st*d,st*d);M[:,np.arange(st*d),np.arange(st*d)]+=1
        m=np.abs(r1).max()
        if not np.isfinite(m): return None
        rhs=np.zeros((K,st*d,d+2));rhs[:,:,:d]=np.tile(np.eye(d),(st,1));rhs[:,:,d]=(s.h[:,None,None]*np.einsum('ij,kjd->kid',s.a,.5*G3)).reshape(K,-1);rhs[:,:,-1]=r1.reshape(K,-1);Z=np.linalg.solve(M,rhs)
        if m<1e-12: break
        U=U+Z[:,:,-1].reshape(U.shape)
    un=np.vstack([u[1:],(E*u[0])[None]]);r2=u+T*s.h[:,None]*np.einsum('j,kjd->kd',s.w,G3)-un; WJ=(T*s.h[:,None,None,None]*s.w[None,:,None,None]*J4).transpose(0,2,1,3).reshape(K,d,st*d);P=WJ@Z
    return U,np.concatenate([r2.ravel(),[u[0,0]]]),P,G3
def mat(P,G3):
    A=np.zeros((K*d+1,K*d+1))
    for k in range(K):
        a=slice(k*d,(k+1)*d);A[a,a]+=np.eye(d)+P[k][:,:d]
        if k<K-1:A[a,(k+1)*d:(k+2)*d]-=np.eye(d)
        else:A[a,0:d]-=np.diag(E)
        A[a,K*d]=P[k][:,d]+s.h[k]*(s.w@(.5*G3[k]))
    A[K*d,0]=1; return A
R=stages(U,u,D); U,r,P,G3=R; c=np.linalg.norm(r); mu=1e-3; t0=time.time(); print('start |r| %.3e'%c,flush=True); it=0
while time.time()-t0<float(tmax):
    A=mat(P,G3); Us,sv,Vt=sl.svd(A,overwrite_a=True,check_finite=False,lapack_driver='gesdd'); b_=Us.T@r; done=False
    for tr in range(10):
        dz=-Vt.T@(sv/(sv**2+mu**2)*b_); du=dz[:-1].reshape(K,d); 
        if np.abs(du).max()<0.5:
            R=stages(U+0*U,u+du,D+dz[-1])
            if R is not None and np.linalg.norm(R[1])<c: done=True; break
        mu*=4
    if not done: print('no step'); break
    U,r,P,G3=R; u=u+du; D+=dz[-1]; c=np.linalg.norm(r); mu=max(mu/8,1e-14); ob=B.obs(U,u,D); it+=1
    print('%d |r| %.3e D %.6f mu %.0e smallest sv %s W/w-1 %+.6f maxF %.4f R %.3f step %.1e t %.0f'%(it,c,D,mu,['%.0e'%x for x in sv[-3:]],ob['W']/w-1,np.abs(ob['F']).max(),u[:,-1].max(),np.abs(du).max(),time.time()-t0),flush=True)
    pickle.dump((n,K,N,b,5,(U,u,D),xm),open(out,'wb'))
    if c<1e-11: print('CONVERGED'); break
