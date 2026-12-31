import os, sys, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_colloc as sc, size_match as sm, size_term as st
from cone_match_bg import Background
bg=Background(sys.argv[1]); J=6; N=int(os.environ.get("NN","48")); b=0.01
col=st.Colloc(bg,2,J=J,N=N,b=b); col.pr.circle=np.array([],float)
lam=col.eig(complex("0.007+0.539j"),say=lambda *a:None); u=col.u*1000
cm=sc.ColMode(col,u,lam); o=sm.Orders(cm,procs=2)
for ab in ((2,0),(1,1)):
    nodes=np.array([o.res[("n",i)][ab][2]["tl"] for i in range(N)])
    print(ab,'tl shape',nodes.shape,'max',np.abs(nodes).max())
    # chebyshev coefficients in sg: nodes from cheb_nodes
    sg=(1+b)*col.s/(col.s+b)
    # fit polynomial via lstsq of Chebyshev basis on t=2*sg-1
    t=2*sg-1
    V=np.polynomial.chebyshev.chebvander(t,N-1)
    c=np.linalg.solve(V,nodes)
    amp=np.abs(c).max(1)
    print(' cheb coef max per degree (every 4th):',np.array2string(amp[::4],precision=1))
    # node values vs x
    print(' |tl| by node (every 6th):',np.array2string(np.abs(nodes).max(1)[::6],precision=2))
