import sys, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/exact4/solver/rt')
import rt_nk_test as T
rt,z=T.load('rt4_24x41/rt4_D4.0000_24x41.npz')
co=T.Coef(rt,(0.2,0.2))
rng=np.random.default_rng(0)
zr=rng.normal(size=co.L)
Jv=rt.jacobian(z); Jc=co.jac_coef(Jv)
print('transform consistency', np.abs(co.row_coef(Jv@zr)-Jc@co.to_coef(zr)).max())
Pinv=T.Coef.principal_inverse(co,z[-1])
W=co.W
# per-column weighted norm of I - Pinv Jc (pure principal-part inverse everywhere)
M=-(Pinv@Jc); M[np.arange(co.L),np.arange(co.L)]+=1
colw=(np.abs(M)*W[:,None]).sum(0)/W
seg=np.zeros(co.L,int)
for s in range(4): seg[co.off[s]:co.off[s+1]]=s
order=np.argsort(colw)[::-1][:8]
for i in order: print('col',i,'field',seg[i],'k',co.kval[i],'n',co.nidx[i],'colsum',colw[i])
for lo,hi in [(0,3),(4,9),(10,17),(18,30),(31,41)]:
    s=(co.nidx>=lo)&(co.nidx<=hi); s[-1]=False
    print('n',lo,hi,'max',colw[s].max(),'median',np.median(colw[s]))
for k in [0,1,2,4,6,8,10,12]:
    s=(co.kabs>=k)&(co.kabs<k+1); s[-1]=False
    print('k',k,'max',colw[s].max(),'median',np.median(colw[s]))
