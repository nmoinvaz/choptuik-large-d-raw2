import sys, time, math, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/aim5/solver/matter')
import border_second as B
FR=B.FR
from scipy.optimize import minimize_scalar
sol=sys.argv[1]; N=int(sys.argv[2]); Xm=float(sys.argv[3]); q=float(sys.argv[4]); K=int(sys.argv[5])
Cut=float(sys.argv[6]) if len(sys.argv)>6 else 1.02
o=FR.Saved(sol)
core=B.core_of(lambda X:o(0,X*Xm))
seg=B.Segment(core,N)
H=q*o(0,seg.g.X*Xm)
seg.dt=1.0  # placeholder
r=seg.ratio(H); seg.dt=0.8/r*1.0
print('ratio',r,'dt',seg.dt)
lnR=math.log(Xm); u0=0.0
t0=time.time()
H,t,u,ratio,top=B.to_zero(seg,H,Xm)
print('first zero t',t,'u',u,'ratio',ratio,'top',top,time.time()-t0)
lnR-=t; uc=u
ref=(seg,H.copy())   # reference zero profile (cone = edge here)
sgn0=np.sign(float((seg.g.D@seg.g.D)[0]@H))
us=[uc]
xs=np.linspace(0.02,1,300)
for k in range(K):
    sg=np.sign(float((seg.g.D@seg.g.D)[0]@H))
    Hr=ref[0].g.at(ref[1][:,None],xs)[:,0]*sg/sgn0
    def res(Xc):
        return float(np.sum((seg.g.at(H[:,None],Xc*xs)[:,0]-Hr)**2))
    m=minimize_scalar(res,bounds=(0.3,1.0),method='bounded',options={'xatol':1e-13})
    Xc=m.x; resid=math.sqrt(m.fun/len(xs))
    Xe=min(1.0,Xc*Cut) if resid<float(sys.argv[7] if len(sys.argv)>7 else 1e-2) else 1.0
    core=B.core_of(lambda X:seg.g.at(H[:,None],Xe*X)[:,0])
    seg2,H2=B.regrid(seg,H,Xe,core,N)
    H2=H2
    seg2.dt=0.8/seg2.ratio(H2)
    lnR+=math.log(Xe)
    H,t,u,ratio,top=B.to_zero(seg2,H2,math.exp(lnR))
    seg=seg2; lnR-=t; uc+=u; us.append(uc)
    print(f'zero {k+2}: maxH {abs(H).max():.3e} Xe {Xe:.6f} cone {Xc:.10f} fit resid {resid:.2e} step t {t:.6f} du {u:.6e} top2mr {top:.4f} time {time.time()-t0:.1f}',flush=True)
g=np.diff(us); print('gap ratios',g[1:]/g[:-1])
