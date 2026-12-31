import os, sys, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_term as st
from cone_match_bg import Background
bg=Background(sys.argv[1]); b=0.01
for N in (48,96):
    sg,Dg,D2g=st.cheb_nodes(N)
    s=b*sg/(1+b-sg); x=np.sqrt(s); x[-1]=1.0
    f=bg.fields(list(x))
    v=np.array([np.atleast_1d(np.asarray(f[xx][0])).ravel() for xx in x])
    t=2*sg-1
    V=np.polynomial.chebyshev.chebvander(t,N-1)
    c=np.linalg.solve(V,v)
    amp=np.abs(c).max(1)
    print(N,'bg fields',v.shape,'cheb coef per degree every 6th',np.array2string(amp[::6],precision=1))
