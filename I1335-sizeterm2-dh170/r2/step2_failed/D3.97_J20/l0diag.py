import sys, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_match as sm, size_term as st
from size_match import *
state,work,guess=sys.argv[1],sys.argv[2],complex(sys.argv[3])
ch=sm.Chain(state,20,36,guess,work=work,procs=2,tol=1e-10)
ch.orders(); ch.round()
o,p0,m=ch.o,ch.P[0],ch.m
lam=m.lam; print("lam",lam,flush=True)
for ab,nu in (((2,0),2*lam),((1,1),2*lam.real)):
    s=sourced0(o,p0,ab,nu)
    u=np.linalg.solve(s.M,s.rhs)
    rr=np.linalg.norm(s.M@u-s.rhs)/np.linalg.norm(s.rhs)
    print(ab,"nu",nu,"|rhs|",np.linalg.norm(s.rhs),"|u|",np.linalg.norm(u),"lin resid",rr,"cond",s.sing[0]/s.sing[-1],flush=True)
    Uu,sv,Vh=np.linalg.svd(s.M)
    c=Uu.conj().T@s.rhs
    print("  rhs comps on last 4 left sv:",np.abs(c[-4:]),"sv",sv[-4:],flush=True)
