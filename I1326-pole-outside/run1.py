import numpy as np,time
from dss import DSS
S=DSS(2,16,16,0.); rng=np.random.default_rng(1)
# check jacobian
ph,R=S.seed(1.3,3.3,1.0); ph=ph+0.01*rng.normal(size=ph.shape)
J=S.jac(ph,R,3.3); nv=ph.size; v=rng.normal(size=nv+S.M+1); e=1e-6
def F(p,R,D): E,ER=S.resid(p,R,D); return np.concatenate([E.ravel(),ER])
fd=(F(ph+e*v[:nv].reshape(ph.shape),R+e*v[nv:-1],3.3+e*v[-1])-F(ph-e*v[:nv].reshape(ph.shape),R-e*v[nv:-1],3.3-e*v[-1]))/(2*e)
print('jac err',np.abs((J@v)[:-1]-fd).max()/np.abs(fd).max())
for amp in (1.0,1.3,1.6):
  for Del in (3.0,3.5,4.):
    for R0 in (0.8,1.2,1.8):
      ph,R=S.seed(amp,Del,R0); r=S.newton(ph,R,Del,maxit=40,damp=0.3)
      if r[4] and np.abs(r[0]).max()>1e-3: print(amp,Del,R0,'->',r[2],np.abs(r[0]).max(),'W',S.area(*r[:3]),r[5][-1])
