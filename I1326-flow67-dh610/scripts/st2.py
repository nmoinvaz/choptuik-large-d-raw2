import sys; ARGS=sys.argv[1:]
from dsf import *
from dss import *
class FromState:
    """H(s, X) of a solved state on rays up to the past light cone"""
    def __init__(o,key,xl=.988):
        d=o.d=Dss(key); from rt_shoot_check import Eqs; x0,ys=d.X[-1][-1],d.Y[-1][-1]
        c=(1-np.cos(np.pi*np.arange(24)/23))/2; xs=x0+(xl-x0)*c; sol=solve_ivp(d.eq.rhs,(x0,xl),ys.ravel(),method='DOP853',rtol=1e-12,atol=1e-13,t_eval=xs[1:]); d.X.append(xs); d.Y.append(list(sol.y.T.reshape(-1,7,d.S.st['M'])))
        Q,_,_,_=rc.readers(); cn=Q.cone_rt(d.S.st); N=len(cn.V); t=2*np.pi*np.arange(-N,3*N)/N; lr=np.concatenate([cn.u+d.S.Delta/2*0+(-k)*d.S.h for k in (-1,0,1,2)]); o.tc,o.lr=t,lr
        # phi at the center: sqrt2 dphi = F dlnT, odd under half a period
        T=2*np.pi; m=4096; tt=np.arange(m)*T/m; F=d.F(tt); lT=np.log(d.T(tt)); from numpy.fft import fft,ifft,fftfreq
        dl=-d.a+np.gradient(np.r_[lT[-3:]+d.h,lT,lT[:3]-d.h]+0)[3:-3]*0; per=lT+d.a*tt; kk=fftfreq(m,1/m); dper=ifft(1j*kk*fft(per)).real; g=F*(-d.a+dper)/math.sqrt(2)          # dphi/dt, odd over 2 pi
        ph=np.exp(-.5j*tt); c_=fft(g*ph)/m; o.kk=kk+.5; o.cph=c_/(1j*o.kk)
    def phic(o,t): return (np.exp(1j*t*o.kk)@o.cph).real
    def __call__(o,s,X):
        d=o.d; tcone=np.interp(s,-(o.lr-o.lr[len(o.lr)//4]),o.tc); t0=tcone-math.log(2)/d.mu; H=o.ray(t0); return H(X)
    def ray(o,t0):
        d=o.d; res=d.ray(t0); 
        # to the light cone: polynomials in x on the last segment
        from evo import cheb; zs,ws,D_=cheb(24); R=res[-1]; x=R[:,0]; a,b=x[0],x[-1]; z=lambda v:2*(v-a)/(b-a)-1; Cq=np.polynomial.chebyshev.chebfit(z(x),R[:,2],14); Cl=np.polynomial.chebyshev.chebfit(z(x),R[:,1],14); val=np.polynomial.chebyshev.chebval
        lrc=val(z(1.),Cl); B=D_.copy(); B[0]=0; B[0,0]=1; I=np.linalg.inv(B); I[:,0]=0; ph=o.phic(t0); seg=[]
        xs=b+(1-b)*(zs+1)/2; res=res+[np.c_[xs,val(z(xs),Cl),val(z(xs),Cq),xs*0,xs*0]]
        for i,R in enumerate(res):
            lr=R[:,1]; w=R[:,2]/math.sqrt(2); c=1.
            if i==0:
                r=np.r_[0,np.exp(lr[1:]-lrc)]; dr=D_@r; p1=np.r_[0,w[1:]/r[1:]]; p1[0]=np.polyfit(r[1:8]/r[7],p1[1:8],6)[-1]; g=p1*dr; w=np.r_[0,w[1:]]; key=r
            else: g=w*(D_@lr); key=lr-lrc
            p=ph+I@g; ph=p[-1]; seg.append((key,p+2/d.n*w))
        from scipy.optimize import brentq
        def bary(q,f):
            e=q-zs; k=np.abs(e)<1e-15
            if k.any(): return f[np.argmax(k)]
            c=ws/e; return (c@f)/c.sum()
        def H(X):
            out=np.empty(len(X))
            for j,v in enumerate(X):
                if v>=1: out[j]=seg[-1][1][-1]; continue
                for i,(k,h) in enumerate(seg):
                    top=k[-1] if i==0 else math.exp(k[-1])
                    if v<=top: break
                t=v if i==0 else math.log(v); g=lambda q:bary(q,k)-t; q=-1. if g(-1.)>=0 else 1. if g(1.)<=0 else brentq(g,-1,1,xtol=1e-15,rtol=1e-15); out[j]=bary(q,h)
            return out
        return H
if __name__=='__main__':
    import dsf; dsf.KN=int(ARGS[6]) if len(ARGS)>6 and ARGS[6].isdigit() else 20
    k,D,S,N=int(ARGS[0]),float(ARGS[1]),int(ARGS[2]),int(ARGS[3]); F=FromState((k,D)); t=time.time(); P=Problem(D-2,F,F.d.h,S,N=N,rtol=float(ARGS[4]) if len(ARGS)>4 else 1e-9); print('state h %.9f; pieces %d, points'%(F.d.h,S),[f.M for f in P.f],'%.1f s'%(time.time()-t)); t=time.time(); r=P.residual(); print('residual of the state: per piece',' '.join('%.0e'%abs(v).max() for v in r),'%.1f s'%(time.time()-t))
    Problem.show='-v' in ARGS; Problem.eps=float(ARGS[7]) if len(ARGS)>7 and ARGS[7][0]!='-' else 0.; ok=True if ARGS[5:6]==['0'] else P.newton(it=int(ARGS[5]) if len(ARGS)>5 else 8); print('h %.9f  minus stored %.2e'%(P.h,P.h-F.d.h)); ok and np.savez('dsf_%d_%g.npz'%(k,D),h=P.h,X=np.array([f.X for f in P.f],dtype=object),H=np.array(P.H,dtype=object),X1=[f.g.X1 for f in P.f],n=D-2,N=N,allow_pickle=True)
