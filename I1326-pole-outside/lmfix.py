import numpy as np,scipy.optimize as so
def lmfree(S,ph,R,Del,nf=60):
    nv=ph.size; w=np.sin(S.sg)
    def F(z):
        p=z[:nv].reshape(S.M,-1); E,ER=S.resid(p,z[nv:nv+S.M],z[-1]); return np.nan_to_num(np.concatenate([E.ravel(),ER,[w@p[:,0]/S.M]]),nan=1e3,posinf=1e3,neginf=-1e3)
    def Jf(z):
        p=z[:nv].reshape(S.M,-1); J=S.jac(p,z[nv:nv+S.M],z[-1]); J[-1,:]=0; J[-1,np.arange(S.M)*(S.N+1)]=w/S.M; return J
    r=so.least_squares(F,np.concatenate([ph.ravel(),R,[Del]]),Jf,max_nfev=nf,x_scale='jac',method='trf',tr_solver='exact')
    return r.x[:nv].reshape(S.M,-1),r.x[nv:-1],r.x[-1],r.cost
