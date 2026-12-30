import sys, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_match as sm, size_term as st
from cone_match_bg import Background
bg=Background('/home/nathan/Worktrees/choptuik-large-d/sizeterm2/hp/data/lowD_states/d4hm_D4.0000_M96.npz')
J=int(sys.argv[1]); g=complex(sys.argv[2])
m=sm.Mode(bg,2,J,guess=g); p=m.p; q=p.q
th,wt,Ys,P=st.projectors(q,8,[0,2,4])
E=8; rho=1e-2
eps=rho*np.exp(2j*np.pi*np.arange(E)/E)
for x in (0.01,0.05):
    i=int(np.argmin(np.abs(m.xs-x))); xx=float(m.xs[i])
    y,yx,yxx=m.derivs(i)
    F=sm.mode_slots(p,m.lam,xx,y,yx,yxx)
    _,_,bgd=sm.st.background_dict(p.bg,xx)
    pr=sm.residual_of(bgd,xx,[(eps,{f:{2:s} for f,s in F.items()})],th,Ys,P,q,[2])[2]
    for nm in ("rr","tt"):
        c=st.cauchy(pr[nm],1,rho); f=np.fft.fft(c,axis=-1)/c.shape[-1]; k=np.fft.fftfreq(c.shape[-1],1/c.shape[-1]).astype(int)
        print(x,nm,{int(kk):"%.1e"%np.abs(f[...,j]).max() for j,kk in enumerate(k) if abs(kk)<=J+4 and kk%2==0})
    sl=slice(p.off[1],p.off[2])
    print(" |H2| harmonics",{int(h):"%.1e"%abs(y[sl][j]) for j,h in enumerate(p.mE)})
