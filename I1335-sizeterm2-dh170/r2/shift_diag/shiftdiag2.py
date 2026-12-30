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
print("sv rel",(sv[-8:]/sv[0]))
Nt=p0.bg.Nt; sl=slice(p0.off[2],p0.off[3])
homog=lambda path:[(x,Y,T) for x,Y,T,_ in path]
tg=np.concatenate([(np.fft.fft(st.background_dict(p0.bg,float(x))[2]["ph_10"])/Nt)[p0.mO%Nt] for x in m.xs])
cols=[]
for K in range(1,9):
    w=Vh[-K].conj()
    yc,_=unwind(homog(s0.pc),w[:s0.nc]); ys,_=unwind(homog(s0.ps),-w[s0.nc:])
    nodes={**ys,**yc}
    cols.append(np.concatenate([nodes[x][sl] for x in m.xs]))
    A=np.array(cols).T
    c,*_=np.linalg.lstsq(A,tg,rcond=None)
    print("K",K,"misfit %.3e"%(np.linalg.norm(A@c-tg)/np.linalg.norm(tg)),"|c|",np.round(np.abs(c),3))
