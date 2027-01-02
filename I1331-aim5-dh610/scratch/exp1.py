import sys, time, numpy as np
sys.argv=['x']
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/aim5/solver/newmath')
import family_referee as R
np.seterr(all='ignore')
o=R.Saved('/home/nathan/Source/out-aim5/in/flow-low-mm5_s1_4_G2.txt')
print('x1',o.x1,'xs',o.xs,'h',o.h,'S',o.S)
N=int(sys.argv[1]) if len(sys.argv)>1 else 16
Xm=1.0
for Xm in (1.0,1.75):
    X=np.r_[0,np.geomspace(1e-7,1,3000)]
    core=1/np.abs(np.gradient(o(0,X),X)).max()
    g=R.Grid(0.5*core/Xm,2.0,N,0.5,N+4)
    print('Xm',Xm,'points',len(g.X),'domains',g.ed)
    H=o(0,g.X*Xm)[:,None]
    H0=H[:,0].copy()
    t0=time.time()
    for k in range(1,5):
        H=g.evolve(H,o.h)
        H=-H
        print(k,'miss',abs(H[:,0]-H0).max(),'time',time.time()-t0,flush=True)
