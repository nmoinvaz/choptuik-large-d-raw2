"""Same equations as dss.py, as an ODE in tau for u=(phi(x_0..x_N),R), antiperiodic in phi and periodic in R after half a period.
Gauss collocation with s stages on K intervals; the stages are eliminated, then a dense solve of size K(N+2)+1."""
import numpy as np, scipy.linalg as sl
from dss import cheb
def gauss(s):
    c,w=np.polynomial.legendre.leggauss(s); c=(c+1)/2; b=w/2
    V=np.vander(c,s,increasing=True); I=np.array([c**(k+1)/(k+1) for k in range(s)]).T; return np.linalg.solve(V.T,I.T).T,b,c
class BVP:
    def __init__(s,n,K,N,b,st=5,knots=None,xm=1.):
        s.n=n;s.K=K;s.N=N;s.b=b;s.st=st; Dy,y=cheb(N); s.y=y
        if b>0: s.x=np.sinh(b*y)/np.sinh(b); xp=b*np.cosh(b*y)/np.sinh(b)
        else: s.x=y.copy(); xp=np.ones(N+1)
        s.x=s.x*xm; xp=xp*xm; s.xm=xm
        bw=(-1.)**np.arange(N+1); bw[0]/=2; bw[-1]/=2; y1=(np.arcsinh(np.sinh(b)/xm)/b if b>0 else 1/xm)
        if xm==1.: s.e1=np.eye(N+1)[-1]
        else: s.e1=bw/(y1-y); s.e1/=s.e1.sum()
        x=s.x; s.D=Dy/xp[:,None]; s.D2=s.D@s.D; Q=s.D.copy(); Q[0]=0;Q[0,0]=1; I0=np.eye(N+1);I0[0,0]=0
        s.Q=np.linalg.solve(Q,I0); s.A=np.linalg.solve(np.diag(x)@s.D+(n-1)*np.eye(N+1),(n-1)*np.eye(N+1)); s.Li=np.linalg.inv(2*np.diag(x)@s.D+n*np.eye(N+1))
        s.a,s.w,s.c=gauss(st); s.kn=np.linspace(0,1,K+1) if knots is None else knots; s.h=np.diff(s.kn)
        s.tn=(s.kn[:-1,None]+s.h[:,None]*s.c[None,:]).ravel()     # stage times in [0,1]
    def G(s,U,src=None,lam=0.,jac=True):
        """U (m,N+2) -> G (m,N+2), dG (m,N+2,N+2)"""
        n,x=s.n,s.x; N1=s.N+1; ph=U[:,:N1]; R=U[:,N1]; px=ph@s.D.T; pxx=ph@s.D2.T; g=np.exp((2*x*px**2)@s.Q.T); gb=g@s.A.T; g1=gb@s.e1; c=g1/(2*R)
        W=x*gb*pxx+(n*gb+(n-1)*(g-gb))*px; H=W/R[:,None]
        if src is not None: H=H+lam*src
        out=np.empty_like(U); out[:,:N1]=-c[:,None]*x*px+H@s.Li.T; out[:,N1]=R-g1/2
        if not jac: return out,None
        m=len(U); J=np.zeros((m,N1+1,N1+1))
        dlg=np.einsum('ij,mj,jk->mik',s.Q,4*x*px,s.D,optimize=True); dg=g[:,:,None]*dlg; dgb=s.A@dg; d1=np.einsum('i,mij->mj',s.e1,dgb)
        dW=(x*gb)[:,:,None]*s.D2+(x*pxx)[:,:,None]*dgb+(n*gb+(n-1)*(g-gb))[:,:,None]*s.D+px[:,:,None]*(dgb+(n-1)*dg)
        J[:,:N1,:N1]=-(c[:,None]*x)[:,:,None]*s.D-(x*px)[:,:,None]*(d1/(2*R)[:,None])[:,None,:]+s.Li@(dW/R[:,None,None])
        J[:,:N1,N1]=(c/R)[:,None]*x*px-(W/R[:,None]**2)@s.Li.T; J[:,N1,:N1]=-d1/2; J[:,N1,N1]=1
        return out,J
    def solve(s,U,u,Del,lam=0.,src=None,mode='D',maxit=15,tol=1e-10,verbose=False,damp=0.5,extra=None):
        """U (K*st,N+2) stages, u (K,N+2) left ends; mode 'D': Delta unknown, 'L': lam unknown (Delta fixed), 'A': both, with row extra"""
        d=s.N+2; K,st=s.K,s.st; E=np.ones(d); E[:-1]=-1; hist=[]; nb=2 if mode=='A' else 1
        for it in range(maxit):
            T=Del/2; G,J=s.G(U,src,lam); G3=G.reshape(K,st,d); J4=J.reshape(K,st,d,d); U3=U.reshape(K,st,d)
            r1=u[:,None,:]+T*s.h[:,None,None]*np.einsum('ij,kjd->kid',s.a,G3)-U3
            un=np.vstack([u[1:],(E*u[0])[None]]); r2=u+T*s.h[:,None]*np.einsum('j,kjd->kd',s.w,G3)-un
            pc=u[0,0]; nr=max(np.abs(r1).max(),np.abs(r2).max(),abs(pc)); hist.append(nr)
            if verbose: print('  it',it,'%.2e D %.8f lam %.3e'%(nr,Del,lam),flush=True)
            if not np.isfinite(nr) or nr>1e6: return U,u,Del,lam,False,hist
            if nr<tol or (it>3 and nr<1e-8 and nr>0.3*hist[-2]): return U,u,Del,lam,True,hist
            # stage matrix  M dU = du_k*1 + T h a dG/d(D,lam) + r1
            M=-np.einsum('k,ij,kjab->kiajb',T*s.h,s.a,J4,optimize=True).reshape(K,st*d,st*d); M[:,np.arange(st*d),np.arange(st*d)]+=1
            cols=[]
            if mode in('D','A'): cols.append(0.5*G3)
            if mode in('L','A'):
                gl=np.zeros_like(G3); gl[:,:,:d-1]=(src@s.Li.T).reshape(K,st,d-1)*T; cols.append(gl)
            rhs=np.zeros((K,st*d,d+nb+1)); rhs[:,:,:d]=np.tile(np.eye(d),(st,1)); 
            for q,cg in enumerate(cols): rhs[:,:,d+q]=(s.h[:,None,None]*np.einsum('ij,kjd->kid',s.a,cg)).reshape(K,-1)
            rhs[:,:,-1]=r1.reshape(K,-1); Z=np.linalg.solve(M,rhs)           # dU = Z[:, :, :d] du + Z[...,d:] dp + Z[...,-1]
            WJ=(T*s.h[:,None,None,None]*s.w[None,:,None,None]*J4).transpose(0,2,1,3).reshape(K,d,st*d); P=WJ@Z   # (K,d,d+nb+1)
            B=np.zeros((K*d+nb,K*d+nb)); f=np.zeros(K*d+nb)
            for k in range(K):
                a=slice(k*d,(k+1)*d); B[a,a]+=np.eye(d)+P[k][:,:d]
                if k<K-1: B[a,(k+1)*d:(k+2)*d]-=np.eye(d)
                else: B[a,0:d]-=np.diag(E)
                for q,cg in enumerate(cols): B[a,K*d+q]=P[k][:,d+q]+s.h[k]*(s.w@cg[k])
                f[a]=-(r2[k]+P[k][:,-1])
            B[K*d,0]=1; f[K*d]=-pc
            if mode=='A':
                tu,tD,tl,val=extra; B[K*d+1,:K*d]=tu.ravel(); B[K*d+1,K*d]=tD; B[K*d+1,K*d+1]=tl; f[K*d+1]=-val(u,Del,lam)
            dz=sl.solve(B,f,overwrite_a=True,overwrite_b=True,check_finite=False); du=dz[:K*d].reshape(K,d); dp=dz[K*d:]
            dU=(Z[:,:,:d]@du[:,:,None])[:,:,0]+Z[:,:,d:d+nb]@dp+Z[:,:,-1]
            al=min(1.,damp/np.abs(dU).max()); u=u+al*du; U=U+al*dU.reshape(U.shape)
            if mode=='D': Del+=al*dp[0]
            elif mode=='L': lam+=al*dp[0]
            else: Del+=al*dp[0]; lam+=al*dp[1]
        return U,u,Del,lam,False,hist
    def eval(s,U,u,Del,t):
        """state at times t in [0,1): collocation polynomial through u_k and the stages"""
        K,st,d=s.K,s.st,s.N+2; nod=np.concatenate([[0],s.c]); w=np.array([1/np.prod(nod[i]-np.delete(nod,i)) for i in range(st+1)]); U3=U.reshape(K,st,d)
        out=np.empty((len(t),d)); k=np.clip(np.searchsorted(s.kn,t,side='right')-1,0,K-1)
        for i,tt in enumerate(t):
            q=(tt-s.kn[k[i]])/s.h[k[i]]; dd=q-nod
            if np.abs(dd).min()<1e-14: W=(np.abs(dd)<1e-14)*1.
            else: W=w/dd; W/=W.sum()
            out[i]=W[0]*u[k[i]]+W[1:]@U3[k[i]]
        return out
    def interp_x(s,o,V):
        xo=np.minimum(s.x/getattr(o,'xm',1.),1.0); yt=np.arcsinh(xo*np.sinh(o.b))/o.b if o.b>0 else xo
        k=np.arange(o.N+1); w=(-1.)**k; w[0]/=2; w[-1]/=2; d=yt[:,None]-o.y[None,:]; ex=np.abs(d)<1e-14; d[ex]=1; W=w/d; W/=W.sum(1,keepdims=True)
        for i in np.where(ex.any(1))[0]: W[i]=ex[i].astype(float)
        return np.hstack([V[:,:-1]@W.T,V[:,-1:]])
    def regrid(s,o,U,u,Del):
        Uo=s.interp_x(o,o.eval(U,u,Del,s.tn)); uo=s.interp_x(o,o.eval(U,u,Del,s.kn[:-1])); return Uo,uo
    def obs(s,U,u,Del):
        """W, and g on the cone, F at the center at the stages"""
        N1=s.N+1; G,_=s.G(U,jac=False); gb1=2*(U[:,N1]-G[:,N1]); R=U[:,N1]; dl=gb1/(2*R)   # d tau_cone / d tau
        # phi along cone: dphi/dtau at x=1 ; g = sqrt2 dphi/dln r = -sqrt2 phi_tau/dl
        g=-np.sqrt(2)*(G[:,:N1]@s.e1)/dl; F=-np.sqrt(2)*G[:,0]; W=(s.h[:,None]*s.w[None,:]).ravel()
        return dict(W=(W*(1-g*g)*dl).sum()*Del/2,g=g,F=F,dl=dl,wt=W*Del/2,rest=(W*(np.abs(g)>0.9)*dl).sum())
def from_dss(B,S,ph,R,Del):
    """start from a Fourier solution of dss.py, shifted so that phi(center)=0 at tau=0"""
    M=S.M; full=np.concatenate([ph,-ph]); cf=np.fft.fft(full,axis=0)/(2*M); k=np.fft.fftfreq(2*M,1/(2*M)); cf[M]=0; cR=np.fft.fft(np.concatenate([R,R]))/(2*M)
    f=lambda t:np.real(np.exp(1j*np.outer(np.pi*np.atleast_1d(t),k))@cf[:,0]); 
    import scipy.optimize as so; tt=np.linspace(0,1,201); v=f(tt); i=np.where(v[:-1]*v[1:]<=0)[0][0]; t0=so.brentq(lambda t:f(t)[0],tt[i],tt[i+1])
    def ev(t): e=np.exp(1j*np.outer(np.pi*(t+t0),k)); return np.hstack([np.real(e@cf),np.real(e@cR)[:,None]])
    class O: pass
    o=O(); o.b=S.b; o.y=S.y; o.N=S.N
    return B.interp_x(o,ev(B.tn)),B.interp_x(o,ev(B.kn[:-1]))
