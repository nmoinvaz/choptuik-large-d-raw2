import sys, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/aim5/solver/matter')
import border_second as B
sol='/home/nathan/Source/out-aim5/in/flow-mm5_s2_4_G2.txt'
N=16; ref=B.Reference(sol,N)
z=np.load('/home/nathan/Source/out-aim5/scratch/modes_s2.npz')
X=np.linspace(0,1,9)
print('S2 h at X',np.round(ref.o(0,X),4))
for k in range(3): print('mode',k+1,'rate',z['rates'][k],np.round(B.mode_fn(z['coef'][k])(X),4))
for eps in (0,-1e-3,1e-3):
    ms=(B.mode_fn(z['coef'][1]),) if eps else ()
    st=B.start_fn(ref.o,1.0,ms,(eps,))
    r=B.run(st,1.0,[],N,cone_ref=ref,stop_after=2)
    print(eps,B.outcome(r),len(r['t']),np.round(r['top'],4),r['t'])
    if eps==0: H0=r['H']
    else: print('  diff',[float(np.abs(a-b).max()) for a,b in zip(r['H'],H0)])
