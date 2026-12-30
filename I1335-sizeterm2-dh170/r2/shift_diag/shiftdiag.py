import sys, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_match as sm, size_term as st
from size_match import *
S='/home/nathan/Worktrees/choptuik-large-d/sizeterm2/hp/data/lowD_states/d4hm_D4.0000_M96.npz'
ch=sm.Chain(S,22,36,-0.017386+0.537403j,work='D4_22',procs=2)
ch.orders(); ch.round()
o,p0,m=ch.o,ch.P[0],ch.m
s0=sourced0(o,p0,(1,1),0.0,fixed={})
U,sv,Vh=np.linalg.svd(s0.M)
print("sv rel",sv[-4:]/sv[0])
for idx in (-1,-2):
    w=Vh[idx].conj()
    homog=lambda path:[(x,Y,T) for x,Y,T,_ in path]
    yc,_=unwind(homog(s0.pc),w[:s0.nc]); ys,_=unwind(homog(s0.ps),-w[s0.nc:])
    nodes={**ys,**yc}
    Nt=p0.bg.Nt
    sl=slice(p0.off[2],p0.off[3])
    print("null index",idx)
    for x in m.xs[::max(1,len(m.xs)//8)]:
        yw=nodes[x][sl]; tg=(np.fft.fft(st.background_dict(p0.bg,float(x))[2]["ph_10"])/Nt)[p0.mO%Nt]
        s=np.vdot(yw,tg)/np.vdot(yw,yw)
        print("x %.3f scale %.3g%+.3gj misfit %.3g |yw| %.2e |tg| %.2e"%(x,s.real,s.imag,np.linalg.norm(s*yw-tg)/np.linalg.norm(tg),np.linalg.norm(yw),np.linalg.norm(tg)))
        if abs(x-0.55)<0.06:
            r=np.abs(s*yw-tg)/(np.abs(tg)+1e-300)
            print("  per odd harmonic (k, |tg|, rel err):",[(int(k),"%.1e"%abs(t),"%.1e"%e) for k,t,e in zip(p0.mO,tg,r) if abs(k)<=9])
