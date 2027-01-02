import sys, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/aim5/solver/matter')
import border_second as B
N=16; I='/home/nathan/Source/out-aim5/in/'
r2=B.Reference(I+'flow-mm5_s2_4_G2.txt',N); r1=B.Reference(I+'flow-low-mm5_s1_4_G2.txt',N)
z=np.load('/home/nathan/Source/out-aim5/scratch/modes_s2.npz')
Xm=float(sys.argv[1]); cut=float(sys.argv[2])
st=B.start_fn(r2.o,Xm,(B.mode_fn(z['coef'][1]),),(-1e-3,))
for q in [float(x) for x in sys.argv[3:]]:
    r=B.run(st,q,[],N,cone_ref=[r2,r1],margin=cut)
    print(q,B.outcome(r),len(r['t']),'top',np.round(r['top'],3).tolist(),'t',np.round(r['t'],3).tolist(),flush=True)
    for f in r['fits']: print('   S2 fit Xc %.5f res %.2e | S1 fit Xc %.5f res %.2e'%(f[0][0],f[0][1],f[1][0],f[1][1]))
