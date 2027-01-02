import numpy as np,time,scipy.optimize as so,pickle,sys
from dss import DSS
def lm(S,ph,R,Del,nf=100,fixD=False):
    nv=ph.size; w=np.sin(S.sg)
    def F(z):
        p=z[:nv].reshape(S.M,-1); E,ER=S.resid(p,z[nv:nv+S.M],Del); return np.nan_to_num(np.concatenate([E.ravel(),ER,[w@p[:,0]/S.M]]),nan=1e3,posinf=1e3,neginf=-1e3)
    def Jf(z):
        p=z[:nv].reshape(S.M,-1); J=S.jac(p,z[nv:nv+S.M],Del); J[-1,:]=0; J[-1,np.arange(S.M)*(S.N+1)]=w/S.M; return J[:,:-1]
    r=so.least_squares(F,np.concatenate([ph.ravel(),R]),Jf,max_nfev=nf,x_scale='jac',bounds=(np.r_[-8*np.ones(nv),0.3*np.ones(S.M)],np.r_[8*np.ones(nv),100*np.ones(S.M)]))
    return r.x[:nv].reshape(S.M,-1),r.x[nv:],r.cost
# fixed Delta, M=24,N=24: cost of the best least-squares point against Delta, several seeds
S=DSS(2,20,24,0.)
res=[]
for Del in np.arange(2.5,9.01,0.5):
    row=[]
    for amp,R0 in ((1.3,1.),(1.6,1.5),(2.,2.)):
        ph,R=S.seed(amp,Del,R0); ph,R,c=lm(S,ph,R,Del,40); row.append((c,np.abs(ph[:,0]).max(),R.min(),R.max(),S.area(ph,R,Del)));
        res.append((Del,c,ph,R))
    print('%.2f '%Del,'  '.join('%.1e a%.2f R%.2f-%.2f W%.3f;'%t for t in row),flush=True)
pickle.dump(res,open('run3.pkl','wb'))
