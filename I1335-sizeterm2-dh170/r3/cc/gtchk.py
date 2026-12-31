import os, sys, numpy as np, scipy.linalg as sla
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_colloc as sc, size_match as sm, size_term as st
from cone_match_bg import Background
bg=Background(sys.argv[1]); J=int(os.environ.get("JJ","6")); N=int(os.environ.get("NN","48")); b=float(os.environ.get("BB","0.01"))
col=st.Colloc(bg,2,J=J,N=N,b=b); col.pr.circle=np.array([],float)
lam=col.eig(complex(os.environ.get("L0","0.007+0.539j")),say=lambda *a:None); u=col.u*1000
print("lam",lam)
cm=sc.ColMode(col,u,lam)
o=sm.Orders(cm,procs=2)
stat=o.static(col.pr,2,2)
EQ=('E1','E2','C','G','T','W')
col6=st.Colloc(bg,2,J=J,N=N,b=b,eqs=EQ); col6.pr.circle=np.array([],float)
for ab,nu in (((2,0),2*lam),((1,1),2*lam.real)):
    rhs4,_,_=sc.rhs_of(o,col,stat,2,ab,nu,os.environ.get("MUT")); u4=sla.lu_solve(sla.lu_factor(col.mat(nu)),rhs4)
    rhs6,hs,_=sc.rhs_of(o,col6,stat,2,ab,nu,os.environ.get("MUT"))
    M6=col6.mat(nu,EQ)
    res=M6@u4-rhs6
    for e in EQ:
        sl=col6.sub[e] if False else None
    # slices in the stacked order
    o0=0
    for e in EQ:
        n=(col6.pr.nO if e=='W' else col6.pr.nE)*N
        print(ab,e,'resid %.2e rhs %.2e'%(np.abs(res[o0:o0+n]).max(),np.abs(rhs6[o0:o0+n]).max()))
        o0+=n
print('mode')
res=col6.mat(lam,EQ)@col.u
o0=0
for e in EQ:
    n=(col6.pr.nO if e=='W' else col6.pr.nE)*N
    print(e,'%.2e'%np.abs(res[o0:o0+n]).max()); o0+=n
print('mode norm',np.abs(col.u).max())
