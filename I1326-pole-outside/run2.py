import numpy as np,time,scipy.optimize as so
from dss import DSS
S=DSS(2,12,16,0.); nv=S.M*(S.N+1)
# least squares (Levenberg-Marquardt) from flat-space seeds
w=np.sin(S.sg)
def F(z):
    ph=z[:nv].reshape(S.M,-1); E,ER=S.resid(ph,z[nv:-1],z[-1]); return np.nan_to_num(np.concatenate([E.ravel(),ER,[w@ph[:,0]/S.M]]),nan=1e3,posinf=1e3,neginf=-1e3)
def Jf(z):
    ph=z[:nv].reshape(S.M,-1); J=S.jac(ph,z[nv:-1],z[-1]); J[-1,:]=0; J[-1,np.arange(S.M)*(S.N+1)]=w/S.M; return J
rng=np.random.default_rng(0)
best=[]
for t in range(60):
    amp=rng.uniform(0.8,2.2); Del=rng.uniform(2.5,8); R0=rng.uniform(0.6,2.5)
    ph,R=S.seed(amp,Del,R0); z=np.concatenate([ph.ravel(),R,[Del]])
    r=so.least_squares(F,z,Jf,method='trf',max_nfev=60,x_scale='jac',bounds=(np.r_[-6*np.ones(nv),0.3*np.ones(S.M),1.5],np.r_[6*np.ones(nv),40*np.ones(S.M),14]))
    ph=r.x[:nv].reshape(S.M,-1)
    best.append((r.cost,r.x[-1],np.abs(ph[:,0]).max(),r.x[nv:-1].min(),r.x[nv:-1].max()))
    if r.cost<1e-2: print('%.2f %.2f %.2f'%(amp,Del,R0),'-> cost %.2e Delta %.5f amp %.3f R %.2f..%.2f W %.4f'%(*best[-1],S.area(ph,r.x[nv:-1],r.x[-1])),flush=True)
