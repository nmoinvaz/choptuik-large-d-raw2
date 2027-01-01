import sys,math,os,numpy as np
RT=os.environ['FLOW_REPO'].rstrip('/')+'/'; sys.path[:0]=[RT+'solver/newmath']; _a=sys.argv; sys.argv=sys.argv[:1]
import os
import reversal_core as rc
from scipy.integrate import solve_ivp
sys.argv=_a
W=os.environ['FLOW_STATES']
class Dss:
    """a solved state: center's phi, F, T against t, and data on rays u = const"""
    def __init__(s,key,xmax=.9,npts=24):
        S=s.S=rc.State(W,key); Q,_,rs,_=rc.readers(); s.rs=rs; st=S.st; s.n=S.n; s.mu=S.mu; s.h=S.h; s.k,s.D=key
        # center: lapse p e^(-a t), T = q e^(-a t)
        s.a=S.Delta/(4*np.pi); NQ=Q.NQ; s.t=2*np.pi*np.arange(NQ)/NQ; d3=st['f']['d3'][0.0]; p=np.exp(-.5*Q.trig(Q.antiderivative(d3),s.t,2*np.pi)); k=np.fft.fftfreq(NQ,1/NQ); s.k_=k
        s.ph=np.fft.fft(p)/NQ; s.qh=s.ph/(s.a-1j*k); 
        from rt_shoot_check import Eqs,unpack_z
        head,parts=rs.read(S.path); cen,node,_,mu=unpack_z(head,parts); eq=Eqs(head['D'],mu,head['M']); N=[0.]+list(head['nodes']); s.X=[]; s.Y=[]
        c=(1-np.cos(np.pi*np.arange(npts)/(npts-1)))/2; s.worst=0
        for i in range(len(N)-1):
            xs=N[i]+(N[i+1]-N[i])*c
            if i==0:
                ys=[]
                XC=float(os.environ.get('FLOW_XC','0.04')); lo=xs[1:][xs[1:]<=XC]; hi=xs[1:][xs[1:]>XC]
                for x in lo: ys.append(eq.centre(cen,x)[0].reshape(7,-1))
                if len(hi):
                    b0=solve_ivp(eq.rhs,(N[1],lo[-1]),node[0].ravel(),method='DOP853',rtol=1e-12,atol=1e-13,t_eval=hi[::-1][1:] if False else list(hi[::-1])+[lo[-1]])
                    yy=list(b0.y.T.reshape(-1,7,head['M'])); s.worst=max(s.worst,np.abs(yy[-1]-ys[-1]).max()); ys+=yy[:-1][::-1]
                else: s.worst=max(s.worst,np.abs(ys[-1]-node[0].reshape(7,-1)).max())
                s.cen=cen; s.eq=eq
            else:
                mid=(N[i]+N[i+1])/2; lo=xs[1:][xs[1:]<=mid]; hi=xs[1:][xs[1:]>mid]
                f1=solve_ivp(eq.rhs,(N[i],mid),node[i-1].ravel(),method='DOP853',rtol=1e-12,atol=1e-13,t_eval=lo); ys=list(f1.y.T.reshape(-1,7,head['M']))
                b1=solve_ivp(eq.rhs,(N[i+1],mid),node[i].ravel(),method='DOP853',rtol=1e-12,atol=1e-13,t_eval=hi[::-1]); ys+=list(b1.y.T.reshape(-1,7,head['M']))[::-1]
                s.worst=max(s.worst,np.abs(f1.y[:,-1]-solve_ivp(eq.rhs,(N[i+1],lo[-1]),node[i].ravel(),method='DOP853',rtol=1e-12,atol=1e-13).y[:,-1]).max())
            s.X.append(xs); s.Y.append(ys)
        s.flip=S.flip
    def ev(s,c,t): return (np.exp(1j*np.outer(np.atleast_1d(t),s.k_))@c).real
    def T(s,t): return np.exp(-s.a*np.atleast_1d(t))*s.ev(s.qh,t)
    def F(s,t):
        t=np.atleast_1d(t); d4=s.rs.fourier(s.S.st['f']['d4'][0.0],t%(4*np.pi),True); return -d4/2*s.ev(s.qh,t)/s.ev(s.ph,t)
    def t_of(s,lnT):
        from scipy.optimize import brentq
        g=np.interp(-lnT,-s.S.lnT,s.S.t); return brentq(lambda t:math.log(s.T(t)[0])-lnT,g-.02,g+.02,xtol=1e-14)
    def ray(s,t0):
        """x, ln(r/T0) , q_v, q_u, y on the ray that leaves the center at t0"""
        mu=s.mu; out=[]; F0=s.F(t0)[0]; T0=s.T(t0)[0]; lap=(np.exp(-s.a*t0)*s.ev(s.ph,t0))[0]; prev=None; f=s.rs.fourier; lnr0=None; base=0.
        for i,(xs,ys) in enumerate(zip(s.X,s.Y)):
            rows=[]
            for j,x in enumerate(xs):
                if x==0:
                    rows.append((0.,mu,0.,0.,0.)); continue
                y=ys[j-1] if i==0 or j>0 else s.Y[i-1][-1]
                t=np.array([(t0+math.log1p(x)/mu)%(4*np.pi)]); w,p2,m2,p4,m4=(f(y[a],t,a>4)[0] for a in (0,1,2,5,6))
                plus,minus=mu-x*p2,mu-x*m2; qv,qu=x*p4/plus,x*m4/minus
                rows.append((x,plus,qv,qu,(s.n-1)*((mu+x*(w-(p2+m2))/2)**2/(plus*minus)-1)))
            out.append(np.array(rows))
        # ln r along the ray: d ln r/dx = plus/(x mu (1+x)); at the center r = lapse x/mu
        res=[]; 
        import evo; x_,w_,D_=evo.cheb(len(s.X[0])); D_=D_; B=D_.copy(); B[0]=0; B[0,0]=1; I=np.linalg.inv(B); I[:,0]=0
        L=math.log(lap/mu)
        for i,R in enumerate(out):
            x=R[:,0]; c=(x[-1]-x[0])/2
            if i==0: g=np.empty(len(x)); g[1:]=(R[1:,1]/(mu*(1+x[1:]))-1)/x[1:]; g[0]=np.polyfit(x[1:7],g[1:7],5)[-1]; a=I@(g*c); lr=np.r_[-np.inf,L+np.log(x[1:])+a[1:]]; L=lr[-1]
            else: lr=L+I@(R[:,1]/(x*mu*(1+x))*c); L=lr[-1]
            res.append(np.c_[x,lr,R[:,2:]])
        s.T0,s.F0,s.lap=T0,F0,lap; return res
    def data(s,t0):
        """the function H(r) = phi + (2/n) r phi_r with r in units of T0, and r_max"""
        from scipy.interpolate import BarycentricInterpolator
        res=s.ray(t0); T0=s.T0; import evo; x_,w_,D_=evo.cheb(len(s.X[0])); B=D_.copy(); B[0]=0; B[0,0]=1; I=np.linalg.inv(B); I[:,0]=0; ph=0.; seg=[]
        for i,R in enumerate(res):
            x=R[:,0]; c=(x[-1]-x[0])/2; r=np.exp(R[:,1])/T0; w=R[:,2]/math.sqrt(2)     # w = r phi_r
            # dphi/dx = w dlnr/dx = qv plus/(x mu (1+x))/sqrt2
            d=np.empty(len(x)); lnr=R[:,1]
            if i==0:
                rr=np.r_[0,r[1:]]; dr=D_@rr/c; d=np.r_[0,w[1:]/r[1:]]; 
                d[0]=np.polyfit(rr[1:7],d[1:7],5)[-1]; d=d*dr; r=rr
            else: d=w*(D_@lnr)/c
            p=ph+I@(d*c); ph=p[-1]; seg.append((r,x,p+2/s.n*np.r_[0 if i==0 else w[0],w[1:]],np.r_[0 if i==0 else R[0,2],R[1:,2]],p))
        s.seg=seg; from evo import cheb
        zs,ws,_=cheb(len(s.X[0]))
        # inversion r -> x by Newton on the barycentric interpolant of ln r (r in the first segment)
        def bary(z,f):
            d=z-zs; k=np.abs(d)<1e-15
            if k.any(): return f[np.argmax(k)]
            c=ws/d; return (c@f)/c.sum()
        def find(q):
            for i,(r,x,H,qv,p) in enumerate(seg):
                if q<=r[-1]*(1+1e-12) or i==len(seg)-1: break
            y=r if i==0 else np.log(r); v=q if i==0 else math.log(q); from scipy.optimize import brentq
            g=lambda z:bary(z,y)-v
            if g(1.)<=0: return i,1.
            if g(-1.)>=0: return i,-1.
            return i,brentq(g,-1,1,xtol=1e-15,rtol=1e-15)
        def H(q): 
            out=np.empty(len(q)); 
            for j,v in enumerate(q): i,z=find(v); out[j]=bary(z,seg[i][2])
            return out
        def Qv(q):
            out=np.empty(len(q)); 
            for j,v in enumerate(q): i,z=find(v); out[j]=bary(z,seg[i][3])
            return out
        s.Qv=Qv; return H,seg[-1][0][-1]

# extra states
import csv as _c
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'states.csv')
if os.path.exists(_p):
    for r in _c.reader(open(_p)):
        key=(int(r[0]),float(r[1]))
        if key not in rc.STATES and key not in rc.TURN_STATES: rc.STATES[key]=r[3]
