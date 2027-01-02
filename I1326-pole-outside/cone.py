"""DSS interior for a prescribed rate g(tau) on the cone: the field equation is dropped at x=1 only; its defect sigma(tau) there measures the
missing regularity. Delta=2H fixed, no phase condition (g fixes the phase)."""
import numpy as np,pickle,sys,time,scipy.linalg as sl
from bvp import *
S3=None
def exact_E(s):
    th=np.linspace(-16,16,40001); l=np.log(np.cosh(th)); g=np.tanh(th); tt=-(-th-l)/(2*(s+1))+(th-l)/(2*(s-1))-np.log((s+g)/s)/(s*s-1)
    a1,a2=-2*(s+1),2*(s-1)
    def E(t):
        t=np.asarray(t,float); y=np.interp(t,tt,g); hi=t>tt[-1]; lo=t<tt[0]; y=np.where(hi,1-(1-g[-1])*np.exp(a1*(t-tt[-1])),y); return np.where(lo,-1+(1+g[0])*np.exp(a2*(t-tt[0])),y)
    return E
class Rate:
    """antiperiodic g with half period H as odd harmonics"""
    def __init__(s,f,H,nh=40):
        s.H=H; M=4*nh; t=np.arange(M)*H/M; v=f(t); k=np.arange(1,2*nh,2); e=np.exp(-1j*np.pi*np.outer(k,t)/H); s.k=k; s.c=2*(e@v)/M
    def __call__(s,t): return np.real(np.exp(1j*np.pi*np.outer(t,s.k)/s.H)@s.c)
    def d(s,t): return np.real(np.exp(1j*np.pi*np.outer(t,s.k)/s.H)@(s.c*1j*np.pi*s.k/s.H))
def chain(s,H,nh=40):
    E=exact_E(s); return Rate(lambda t:sum((-1)**m*E(t-m*H) for m in range(-12,13)),H,nh)
def mix(a,b,l): r=Rate(lambda t:0*t,a.H,len(a.k)); r.c=(1-l)*a.c+l*b.c; return r
class Cone(BVP):
    def Gc(s,U,rate,H,jac=True):
        N1=s.N+1; G,J=s.G(U,jac=jac); R=U[:,N1]; gb1=2*(R-G[:,N1]); dl=gb1/(2*R); tc=H*s.tn-np.log(R); g=rate(tc); P=-g*dl/np.sqrt(2)
        v=s.Li[:,-1]/s.Li[-1,-1]; sig=(P-G[:,N1-1])/s.Li[-1,-1]; G2=G.copy(); G2[:,:N1]+=(P-G[:,N1-1])[:,None]*v
        if not jac: return G2,None,sig
        gp=rate.d(tc); dP=np.zeros_like(U); dgb=-2*J[:,N1,:].copy(); dgb[:,N1]+=2    # d gb1
        dP+=-(g/np.sqrt(2)/(2*R))[:,None]*dgb; dP[:,N1]+=g*dl/R/np.sqrt(2)+gp*dl/R/np.sqrt(2)
        J2=J.copy(); J2[:,:N1,:]+=v[None,:,None]*(dP-J[:,N1-1,:])[:,None,:]; return G2,J2,sig
    def solvec(s,U,u,H,rate,maxit=12,tol=1e-9,damp=0.5,verbose=False):
        d=s.N+2;K,st=s.K,s.st;E=np.ones(d);E[:-1]=-1;hist=[];T=H
        for it in range(maxit):
            G,J,sig=s.Gc(U,rate,H); G3=G.reshape(K,st,d);J4=J.reshape(K,st,d,d);U3=U.reshape(K,st,d)
            r1=u[:,None,:]+T*s.h[:,None,None]*np.einsum('ij,kjd->kid',s.a,G3)-U3; un=np.vstack([u[1:],(E*u[0])[None]]); r2=u+T*s.h[:,None]*np.einsum('j,kjd->kd',s.w,G3)-un
            nr=max(np.abs(r1).max(),np.abs(r2).max()); hist.append(nr)
            if verbose: print('   it',it,'%.2e'%nr,flush=True)
            if not np.isfinite(nr) or nr>1e6: return U,u,False,sig,hist
            if nr<tol: return U,u,True,sig,hist
            M=-np.einsum('k,ij,kjab->kiajb',T*s.h,s.a,J4,optimize=True).reshape(K,st*d,st*d);M[:,np.arange(st*d),np.arange(st*d)]+=1
            rhs=np.zeros((K,st*d,d+1));rhs[:,:,:d]=np.tile(np.eye(d),(st,1));rhs[:,:,-1]=r1.reshape(K,-1);Z=np.linalg.solve(M,rhs)
            WJ=(T*s.h[:,None,None,None]*s.w[None,:,None,None]*J4).transpose(0,2,1,3).reshape(K,d,st*d);P=WJ@Z;B=np.zeros((K*d,K*d));f=np.zeros(K*d)
            for k in range(K):
                a=slice(k*d,(k+1)*d);B[a,a]+=np.eye(d)+P[k][:,:d]
                if k<K-1:B[a,(k+1)*d:(k+2)*d]-=np.eye(d)
                else:B[a,0:d]-=np.diag(E)
                f[a]=-(r2[k]+P[k][:,-1])
            du=sl.solve(B,f,overwrite_a=True,overwrite_b=True,check_finite=False).reshape(K,d);dU=(Z[:,:,:d]@du[:,:,None])[:,:,0]+Z[:,:,-1];al=min(1.,damp/np.abs(dU).max());u=u+al*du;U=U+al*dU.reshape(U.shape)
        return U,u,False,sig,hist
def center_F(B,U,u,H): G,_=B.G(U,jac=False); return -np.sqrt(2)*G[:,0]
if __name__=='__main__':
    n=2.; s=np.sqrt(3.); K,N,b=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); Hend=float(sys.argv[4]); tag=sys.argv[5]
    q0=pickle.load(open('b1_D4.pkl','rb')); o=BVP(*q0[:5]); B=Cone(n,K,N,b); U,u=B.regrid(o,*q0[5]); H=q0[5][2]/2; q=BVP.solve(B,U,u,2*H); U,u,D=q[:3]; H=D/2
    ob=B.obs(U,u,D); tc=H*B.tn-np.log(U[:,-1]); nh=14     # rate of solution 1 as odd harmonics by least squares
    k=np.arange(1,2*nh,2); A=np.hstack([np.cos(np.pi*np.outer(tc,k)/H),np.sin(np.pi*np.outer(tc,k)/H)]); c=np.linalg.lstsq(A,ob['g'],rcond=None)[0]; r1=Rate(lambda t:0*t,H,nh); r1.c=c[:nh]-1j*c[nh:]
    print('fit',np.abs(r1(tc)-ob['g']).max()); t0=time.time()
    q=B.solvec(U,u,H,r1,verbose=True); print('solution 1 from its rate: ok',q[2],'max sigma %.1e'%np.abs(q[3]).max(),flush=True); U,u=q[:2]
    # align the chain with solution 1: zero of g going up
    import scipy.optimize as so; tt=np.linspace(0,2*H,400); v=r1(tt); i=np.where((v[:-1]<0)&(v[1:]>=0))[0][0]; z0=so.brentq(lambda t:r1(np.array([t]))[0],tt[i],tt[i+1]); print('zero',z0)
    def ch(H,nh=40): E=exact_E(s); return Rate(lambda t:sum((-1)**m*E(t-z0-m*H) for m in range(-14,15)),H,nh)
    c1=ch(H,nh); l=0.; dl=0.2
    while l<1:
        l2=min(1,l+dl); q=B.solvec(U,u,H,mix(r1,c1,l2)); 
        if q[2]: U,u=q[:2]; l=l2; print('mix %.3f sigma %.2e R %.3f..%.3f t %.0f'%(l,np.abs(q[3]).max(),U[:,-1].min(),U[:,-1].max(),time.time()-t0),flush=True); dl*=1.5
        else: dl/=2
        if dl<1e-3: print('stuck in mix'); break
    dH=0.05
    while H<Hend and l>=1:
        q=B.solvec(U,u,H+dH,ch(H+dH)); 
        if q[2]:
            H+=dH; U,u=q[:2]; F=center_F(B,U,u,H); wt=(B.h[:,None]*B.w[None,:]).ravel(); print('H %.4f Delta %.4f sigma rms %.3e max %.3e maxF %.3f R %.3f..%.3f it %d t %.0f'%(H,2*H,np.sqrt((q[3]**2*wt).sum()),np.abs(q[3]).max(),np.abs(F).max(),U[:,-1].min(),U[:,-1].max(),len(q[4]),time.time()-t0),flush=True); pickle.dump((n,K,N,b,5,(U,u,2*H)),open('%s_%.3f.pkl'%(tag,H),'wb')); dH=min(dH*1.3,0.15)
        else: dH/=2
        if dH<1e-3: print('stuck'); break
