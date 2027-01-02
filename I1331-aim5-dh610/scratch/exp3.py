import sys, time, math, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/aim5/solver/matter')
import border_second as B
sol='/home/nathan/Source/out-aim5/in/flow-low-mm5_s1_4_G2.txt'
N=16
ref=B.Reference(sol,N)
start=B.start_fn(ref.o,1.0)
for q in (1+1e-3,1-1e-3,1.0):
    sch=[]
    t0=time.time()
    r=B.run(start,q,sch,N,cone_ref=ref)
    print(q,r['status'],r['last'],'zeros',len(r['t']),'top',np.round(r['top'],4),'Xc',np.round(r['Xc'],5),'resid',np.array(r['resid']).round(6),time.time()-t0)
