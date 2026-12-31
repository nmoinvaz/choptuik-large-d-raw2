import os, sys, numpy as np, scipy.linalg as sla
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_colloc as sc, size_match as sm, size_term as st
from cone_match_bg import Background
bg=Background(sys.argv[1]); J=int(os.environ.get("JJ","6")); N=int(os.environ.get("NN","32")); b=float(os.environ.get("BB","0.01"))
lam=complex(os.environ.get("L0","0.007075+0.538627j"))
l=int(os.environ.get("LL","4"))
col=st.Colloc(bg,l,J=J,N=N,b=b); col.pr.circle=np.array([],float)
M=col.mat(2*lam)
U,S,Vh=sla.svd(M)
print('sv tail',S[-6:])
for k in (1,2,3):
    v=Vh[-k].conj()
    print('vector',k,'sv',S[-k])
    for f in col.names:
        nh=col.nf[f]; a=v[col.col[f]:col.col[f]+nh*N].reshape(nh,N)
        print(' ',f,'max by node (every 4th)',np.round(np.abs(a).max(0)[::4],3),'by harm',np.round(np.abs(a).max(1),2))
