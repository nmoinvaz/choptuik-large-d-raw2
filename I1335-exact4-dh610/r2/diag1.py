import sys, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/exact4/solver/rt')
import rt_nk_test as T
rt,z=T.load('rt4_24x41/rt4_D4.0000_24x41.npz')
co=T.Coef(rt,(0.2,0.2))
Jv=rt.jacobian(z); Jc=co.jac_coef(Jv)
# consistency: J (to_val a) vs Jc a
rng=np.random.default_rng(0)
a=np.zeros(co.L,complex); a[:-1]=(rng.normal(size=co.L-1)+1j*rng.normal(size=co.L-1))*0
idx=[100,900,2000,3000]
for i in idx: a[i]=1
v=co.to_val(a.real)  # real part only test
lhs=co.row_coef(Jv@v)
rhs=Jc@a.real
print('transform consistency', np.abs(lhs-rhs).max(), np.abs(lhs).max())
P=T.Coef.principal_inverse(co,z[-1])
Pm=sps_inv=None
import scipy.sparse.linalg as sl
# diag compare
d=np.diag(Jc)
import scipy.sparse as sps
for s,name in enumerate(['w1','w2','w3','w4']):
    sl_=slice(co.off[s],co.off[s+1])
    k=co.kval[sl_]; n=co.nidx[sl_]
    pred=(2 if s==0 else 1)*(1j*k+z[-1]*(n+1))
    sel=(n>=15)&(n<=20)&(np.abs(k)<=3)
    print(name,'diag/pred',np.round((d[sl_][sel]/pred[sel])[:6],3))
# offdiag weighted column sums of Jc-P : P itself
Pinv=P
Pfull=np.linalg.inv(Pinv.toarray())
R=Jc-Pfull
W=co.W
colw=(np.abs(R)*W[:,None]).sum(0)/W
n=co.nidx
for lo,hi in [(0,3),(5,8),(10,14),(18,24),(30,40)]:
    s=(n>=lo)&(n<=hi)&(np.abs(co.kabs)<=3); s[-1]=False
    print('n',lo,hi,'max col sum R',colw[s].max(), 'mean',colw[s].mean())
