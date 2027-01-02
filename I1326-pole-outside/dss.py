"""My own DSS solver, written from the field equations only. Massless scalar field, D=n+2, R_ab = 2 n d_a phi d_b phi.
Bondi coordinates: ds^2 = -g gb du^2 - 2 g du dr + r^2 dOmega_n, u = proper time at the center (g=1 there), T=-u.
  (ln g)_r = 2 r phi_r^2 ;  r gb_r + (n-1) gb = (n-1) g ;  2 r phi_ur + n phi_u = r gb phi_rr + (n gb + (n-1)(g-gb)) phi_r
DSS: tau=-ln T, x=r/(T R(tau)), light cone (dr/du=-gb/2) at x=1: R' - R + gb(tau,1)/2 = 0.
One unknown field phi(tau,x), phi(tau+Delta/2)=-phi. Chebyshev in y, x = map(y); Fourier in tau. Newton with exact Jacobian."""
import numpy as np, scipy.linalg as sl
def cheb(N):
    k=np.arange(N+1); y=-np.cos(np.pi*k/N); c=np.ones(N+1); c[0]=c[-1]=2; c*=(-1.)**k
    X=np.tile(y,(N+1,1)).T; dX=X-X.T; D=np.outer(c,1/c)/(dX+np.eye(N+1)); D-=np.diag(D.sum(1)); return D*2,(y+1)/2
def fourier_half(M,sign):
    """derivative d/ds on s_j = pi j/M, j<M, for functions with f(s+pi)=sign f(s)"""
    N=2*M; h=np.pi/M; j=np.arange(N); col=np.zeros(N); col[1:]=0.5*(-1.)**j[1:]/np.tan(j[1:]*h/2)
    full=sl.toeplitz(col,-col); return full[:M,:M]+sign*full[:M,M:]
class DSS:
    def __init__(s,n,M,N,b):
        s.n=n;s.M=M;s.N=N;s.b=b
        Dy,y=cheb(N)
        if b>0: s.x=np.sinh(b*y)/np.sinh(b); xp=b*np.cosh(b*y)/np.sinh(b)
        else: s.x=y.copy(); xp=np.ones(N+1)
        s.y=y; s.D=Dy/xp[:,None]; s.D2=s.D@s.D
        K=s.D.copy(); K[0]=0; K[0,0]=1; I0=np.eye(N+1); I0[0,0]=0
        s.Q=np.linalg.solve(K,I0)                      # antiderivative vanishing at 0
        s.A=np.linalg.solve(np.diag(s.x)@s.D+(n-1)*np.eye(N+1),(n-1)*np.eye(N+1))
        s.Do=fourier_half(M,-1); s.De=fourier_half(M,+1); s.sg=np.pi*np.arange(M)/M
    def fields(s,ph):
        px=ph@s.D.T; g=np.exp((2*s.x*px**2)@s.Q.T); gb=g@s.A.T; return px,g,gb
    def resid(s,ph,R,Del,lam=0.,src=None):
        n,x=s.n,s.x; om=2*np.pi/Del
        px,g,gb=s.fields(ph); pxx=ph@s.D2.T; c=gb[:,-1]/(2*R)
        P=om*(s.Do@ph)+x*c[:,None]*px; Px=P@s.D.T
        B=x*gb*pxx+(n*gb+(n-1)*(g-gb))*px
        E=2*x*Px+n*P-B/R[:,None]
        if src is not None: E=E-lam*src
        ER=om*(s.De@R)-R+gb[:,-1]/2
        return E,ER
    def jac(s,ph,R,Del,src=None,phase=None):
        n,x,M,N1=s.n,s.x,s.M,s.N+1; om=2*np.pi/Del
        px,g,gb=s.fields(ph); pxx=ph@s.D2.T; gb1=gb[:,-1]; c=gb1/(2*R)
        L=2*x[:,None]*s.D+n*np.eye(N1)     # acts on P
        nv=M*N1; J=np.zeros((nv+M+1,nv+M+1))
        # tau derivative part
        for j in range(M):
            for k in range(M):
                if s.Do[j,k]!=0: J[j*N1:(j+1)*N1,k*N1:(k+1)*N1]=om*s.Do[j,k]*L
        for j in range(M):
            dlg=s.Q@(4*(x*px[j])[:,None]*s.D); dg=g[j][:,None]*dlg; dgb=s.A@dg; d1=dgb[-1]
            dP=c[j]*x[:,None]*s.D+np.outer(x*px[j],d1/(2*R[j]))
            dB=(x*gb[j])[:,None]*s.D2+(x*pxx[j])[:,None]*dgb+(n*gb[j]+(n-1)*(g[j]-gb[j]))[:,None]*s.D+px[j][:,None]*(dgb+(n-1)*dg)
            J[j*N1:(j+1)*N1,j*N1:(j+1)*N1]+=L@dP-dB/R[j]
            B=x*gb[j]*pxx[j]+(n*gb[j]+(n-1)*(g[j]-gb[j]))*px[j]
            J[j*N1:(j+1)*N1,nv+j]=L@(-c[j]/R[j]*x*px[j])+B/R[j]**2
            J[nv+j,j*N1:(j+1)*N1]=d1/2
        J[nv:nv+M,nv:nv+M]=om*s.De-np.eye(M)
        # last column: Delta or lambda
        if src is None:
            J[:nv,-1]=((-om/Del)*(s.Do@ph)@L.T).ravel(); J[nv:nv+M,-1]=(-om/Del)*(s.De@R)
        else: J[:nv,-1]=-src.ravel()
        return J
    def newton(s,ph,R,Del,lam=0.,src=None,maxit=30,tol=1e-11,verbose=False,damp=1.0):
        """phase condition: first cosine/sine harmonic of phi at the center has no sine part"""
        nv=s.M*(s.N+1); w=np.sin(s.sg); hist=[]
        for it in range(maxit):
            E,ER=s.resid(ph,R,Del,lam,src); pc=w@ph[:,0]/s.M
            F=np.concatenate([E.ravel(),ER,[pc]]); nr=np.abs(F).max(); hist.append(nr)
            if verbose: print(it,'%.3e'%nr,'Delta=%.10f lam=%.3e'%(Del,lam),flush=True)
            if not np.isfinite(nr) or nr>1e8: return ph,R,Del,lam,False,hist
            if nr<tol or (it>3 and nr<1e-8 and hist[-1]>0.3*hist[-2]): return ph,R,Del,lam,True,hist
            J=s.jac(ph,R,Del,src); J[-1,:]=0; J[-1,np.arange(s.M)*(s.N+1)]=w/s.M
            d=sl.solve(J,-F,overwrite_a=True,check_finite=False)
            dph=d[:nv].reshape(ph.shape); a=min(1.,damp/np.abs(dph).max())
            # backtrack
            for _ in range(8):
                p2=ph+a*dph; R2=R+a*d[nv:nv+s.M]
                if src is None: D2,l2=Del+a*d[-1],lam
                else: D2,l2=Del,lam+a*d[-1]
                if R2.min()>0.05 and D2>0.5:
                    E2,ER2=s.resid(p2,R2,D2,l2,src); n2=max(np.abs(E2).max(),np.abs(ER2).max())
                    if np.isfinite(n2) and (n2<3*nr): break
                a/=2
            if a*np.abs(dph).max()<1e-12 and nr<1e-7: return p2,R2,D2,l2,True,hist
            ph,R,Del,lam=p2,R2,D2,l2
        return ph,R,Del,lam,nr<1e-7,hist
    def seed(s,amp,Del,R0):
        z,wz=np.polynomial.legendre.leggauss(40); z=(z+1)/2; wz=wz/2
        om=2*np.pi/Del; ph=np.zeros((s.M,s.N+1))
        for zz,ww in zip(z,wz): ph+=ww*amp*np.cos(s.sg[:,None]-om*np.log(1-s.x[None,:]*zz))
        return ph,R0*np.ones(s.M)
    def regrid(s,o,ph,R):
        """from solver o to s: Fourier in tau, barycentric in y"""
        def tf(a,sign,Mnew):
            full=np.concatenate([a,sign*a],0); N=2*o.M; c=np.fft.fft(full,axis=0)/N; k=np.fft.fftfreq(N,1/N)
            if N%2==0: c[N//2]=0
            return np.real(np.exp(1j*np.outer(np.pi*np.arange(Mnew)/Mnew,k))@c)
        p=tf(ph,-1,s.M); R2=tf(R[:,None],1,s.M)[:,0]
        yt=np.arcsinh(s.x*np.sinh(o.b))/o.b if o.b>0 else s.x
        k=np.arange(o.N+1); w=(-1.)**k; w[0]/=2; w[-1]/=2
        d=yt[:,None]-o.y[None,:]; ex=np.abs(d)<1e-14; d[ex]=1; W=w/d; W/=W.sum(1,keepdims=True)
        for i in np.where(ex.any(1))[0]: W[i]=ex[i].astype(float)
        return p@W.T,R2
    def cone(s,ph,R,Del):
        """rate g=sqrt2 dphi/dln r along the past light cone, and dtau_cone/dtau, tau_cone=-ln r"""
        px,g,gb=s.fields(ph); om=2*np.pi/Del; pt=om*(s.Do@ph)[:,-1]; gb1=gb[:,-1]
        # r=T R: dln r/dtau = -1+R'/R = -gb1/(2R);  phi along x=1: dphi/dtau = phi_tau(x=1)
        dl=-gb1/(2*R); return np.sqrt(2)*pt/dl, -dl
    def area(s,ph,R,Del):
        G,d=s.cone(ph,R,Del); return ((1-G**2)*d).mean()*Del/2
    def center(s,ph,Del):
        return -np.sqrt(2)*(2*np.pi/Del)*(s.Do@ph)[:,0]    # F = sqrt2 dphi/dln T
