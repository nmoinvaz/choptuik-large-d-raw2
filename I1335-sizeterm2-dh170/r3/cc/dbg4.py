import os, sys, numpy as np, scipy.linalg as sla
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_colloc as sc, size_match as sm, size_term as st
from cone_match_bg import Background
bg=Background(sys.argv[1]); J=int(os.environ.get("JJ","6")); N=int(os.environ.get("NN","48")); b=float(os.environ.get("BB","0.01"))
lam=complex(os.environ.get("L0","0.007075+0.538627j"))
for l in (2,4):
    col=st.Colloc(bg,l,J=J,N=N,b=b); col.pr.circle=np.array([],float)
    for nu in (lam, 2*lam, 2*lam.real):
        M=col.mat(nu)
        sv=sla.svdvals(M)
        print('l',l,'nu',nu,'n',M.shape[0],'smallest sv',sv[-4:][::-1],'ratio',sv[-1]/sv[0], flush=True)
