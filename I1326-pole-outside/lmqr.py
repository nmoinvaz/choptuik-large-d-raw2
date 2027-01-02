"""Levenberg-Marquardt on the full problem (phi,R,Delta), QR of the damped system"""
import pickle,numpy as np,sys,time,scipy.linalg as sl
from dss import DSS
a=sys.argv; r0=pickle.load(open(a[1],'rb')); out=a[2]; M,N,b=int(a[3]),int(a[4]),float(a[5]); nit=int(a[6]); n=r0[0]
S0=DSS(*r0[:4]); S=DSS(n,M,N,b); ph,R=S.regrid(S0,r0[4][0],r0[4][1]); Del=r0[4][2]; nv=ph.size; ws=np.sin(S.sg); mu=float(a[7]) if len(a)>7 else 1e-3; w=2*np.arctanh(1/np.sqrt(n+1))
def F(ph,R,D): E,ER=S.resid(ph,R,D); return np.concatenate([E.ravel(),ER,[ws@ph[:,0]/S.M]])
f=F(ph,R,Del); c=(f@f); t0=time.time(); print('start cost %.3e max %.2e'%(c,np.abs(f).max()),flush=True)
for it in range(nit):
    J=S.jac(ph,R,Del); J[-1]=0; J[-1,np.arange(S.M)*(S.N+1)]=ws/S.M; m=len(f)
    Q,Rq=sl.qr(J,mode='economic',overwrite_a=True,check_finite=False); qf=Q.T@f
    for tr in range(6):
        # damped: min |Rq d + qf|^2 + mu^2|d|^2
        A=np.vstack([Rq,mu*np.eye(m)]); d=-sl.lstsq(A,np.concatenate([qf,np.zeros(m)]),lapack_driver='gelsy',check_finite=False)[0]
        p2=ph+d[:nv].reshape(ph.shape); R2=R+d[nv:-1]; D2=Del+d[-1]; f2=F(p2,R2,D2); c2=f2@f2
        if np.isfinite(c2) and c2<c: break
        mu*=5
    else: print('no step'); break
    ph,R,Del,f,c=p2,R2,D2,f2,c2; mu=max(mu/6,1e-13)
    print(it,'cost %.3e max %.2e Delta %.6f mu %.1e W/w-1 %+.6f amp %.4f Rmax %.3f step %.2e t %.0f'%(c,np.abs(f).max(),Del,mu,S.area(ph,R,Del)/w-1,np.abs(ph[:,0]).max(),R.max(),np.abs(d).max(),time.time()-t0),flush=True)
    pickle.dump((n,M,N,b,(ph,R,Del)),open(out,'wb'))
    if c<1e-18: break
