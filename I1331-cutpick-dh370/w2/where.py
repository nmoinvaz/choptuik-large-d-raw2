import sys; sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter')
import numpy as np, one_strength as O
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    kw,A=O.args(sys.argv[1:]); cfg=O.configure(kw); cfg['snap']=int(kw.get('snap',1600)); cone=O.load_cone(kw['cone']); name=A[0]; p0=float(A[1]); d=float(A[2])
    with ProcessPoolExecutor(2) as ex:
        a,b=[r for _,r in ex.map(O.job,[(name,p0,cfg,cone,False),(name,p0+d,cfg,cone,False)])]
    G=O.grid(cfg.get('J',80))
    for (n,u,s,F),(n2,u2,s2,F2) in zip(a['snaps'],b['snaps']):
        D=np.abs(F2-F); i=D.argmax(); c=np.polynomial.chebyshev.chebfit(np.cos(np.pi*np.arange(G.J+1)/G.J),F2-F,G.J)
        print(f"n {n:6d} u {u:.5f} s {s:.3e} max {D.max():.2e} at j {i} x {G.x[i]:.3f}  |dF| at x=1: {D[-1]:.1e} x=0: {D[0]:.1e}  cheb tail(last 10)/head {np.abs(c[-10:]).max()/np.abs(c).max():.1e}")
