import sys, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_match as sm, size_term as st
from size_match import *
ch=sm.Chain(sys.argv[1],22,36,-0.017386+0.537403j,work='D4_22',procs=2)
ch.orders(); ch.round()
o,p0,m=ch.o,ch.P[0],ch.m
s0=sourced0(o,p0,(1,1),0.0,fixed={})
U,sv,Vh=np.linalg.svd(s0.M)
w=Vh[-1].conj()
homog=lambda path:[(x,Y,T) for x,Y,T,_ in path]
yc,_=unwind(homog(s0.pc),w[:s0.nc]); ys,_=unwind(homog(s0.ps),-w[s0.nc:])
nodes={**ys,**yc}
Nt=p0.bg.Nt
def td(coef):
    a=np.zeros(Nt,complex); a[p0.mO%Nt]=coef; return np.fft.ifft(a)*Nt
xs=list(m.xs)[::max(1,len(m.xs)//7)]
G=[]
for x in xs:
    chi=td(nodes[x][slice(p0.off[2],p0.off[3])])
    ph=st.background_dict(p0.bg,float(x))[2]["ph_10"]
    ph=np.asarray(ph)
    g=chi/ph
    G.append(g)
    i=np.argsort(-np.abs(ph))[:3]
    print("x %.3f"%x," |ph|max %.2e"%abs(ph).max(),"ratio at 4 well-conditioned pts:",[ "%.3g%+.3gj"%(g[j].real,g[j].imag) for j in np.argsort(-np.abs(ph))[:4]])
