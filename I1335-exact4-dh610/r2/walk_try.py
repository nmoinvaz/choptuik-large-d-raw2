import sys, time, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/exact4/solver/rt')
from rt_model import RT
d=np.load('rt4_24x41/rt4_D4.0000_24x41.npz')
Nt,N=int(d['Nt']),int(d['N'])
zs=[(4.0,d['z'])]
D=4.0
step=float(sys.argv[1]); Dend=float(sys.argv[2])
while D>Dend+1e-9:
    D=round(D-step,6)
    if len(zs)>=2:
        (Da,za),(Db,zb)=zs[-2],zs[-1]
        z0=zb+(zb-za)*(D-Db)/(Db-Da)
    else: z0=zs[-1][1]
    m=RT(D,Nt,N)
    t=time.time()
    z,ok,h=m.newton(z0,tol=1e-12,it_max=12,verbose=False)
    print(D,ok,['%.1e'%x for x in h],'Delta %.10f'%m.delta(z)[0],'mu %.8f'%z[-1],'%.0fs'%(time.time()-t),flush=True)
    if not ok: break
    zs.append((D,z)); np.savez(f'walk24_D{D:.4f}.npz',z=z,D=D,Nt=Nt,N=N)
