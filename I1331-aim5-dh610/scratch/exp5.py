import sys, time, math, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/aim5/solver/matter')
import border_second as B
sol='/home/nathan/Source/out-aim5/in/flow-mm5_s2_4_G2.txt'
N=int(sys.argv[1]); mode=int(sys.argv[2]); eps=float(sys.argv[3])
ref=B.Reference(sol,N); print('half',ref.half,'ref t',ref.t,'u',ref.u,flush=True)
z=np.load('/home/nathan/Source/out-aim5/scratch/modes_s2.npz')
ms=(B.mode_fn(z['coef'][mode-1]),) if eps else ()
start=B.start_fn(ref.o,1.0,ms,(eps,))
for q in [float(x) for x in sys.argv[4:]]:
    t0=time.time()
    r=B.run(start,q,[],N,cone_ref=ref)
    print(q,B.outcome(r),'zeros',len(r['t']),'last',round(r['last'],4),'top',np.round(r['top'],3).tolist(),'Xc',np.round(r['Xc'],4).tolist(),'u gaps',np.array(r['u']).round(6).tolist(),round(time.time()-t0,1),flush=True)
