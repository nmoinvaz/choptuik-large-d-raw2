import pickle,sys,numpy as np,scipy.optimize as so
from bvpx import *
q=pickle.load(open('b1_D4.pkl','rb')); o=BVP(*q[:5]); K,N,b=18,110,1.5; B=BVP(2,K,N,b); U,u=B.regrid(o,*q[5][:3]); z=B.solve(U,u,q[5][2]); D1=z[2]; print('Delta',D1,flush=True)
S=np.geomspace(.16,.012,17); Y=[]
for wd in S:
    L=[]
    for al in (0.,90.):
        src=np.cos(np.pi*B.tn-np.deg2rad(al))[:,None]*np.exp(-((1-B.x)/wd)**2)[None,:]; r=B.solve(z[0],z[1],D1+2e-4,0.,src,mode='L',maxit=12); L.append(1e-4/r[3] if r[4] else np.nan)
    Y.append(L)
Y=np.array(Y); print(np.c_[S,Y])
pickle.dump((S,Y),open('width.pkl','wb')); l=np.log(S)
def model(x,nj):
    q,om=x; out=[]
    c=[np.exp(-q*l)*f(om*(2*j+1)*l) for j in range(nj) for f in (np.cos,np.sin)]; A=np.array(c).T; W=1/np.exp(-q*l)[:,None]
    return A,W
def res(x,nj):
    A,W=model(x,nj); s,*_=np.linalg.lstsq(A*W,Y*W,rcond=None); return ((A@s-Y)*W).ravel()
for nj in (1,2):
    for x0 in ((.6,3.),(1.,2.),(.3,4.)):
        r=so.least_squares(res,x0,args=(nj,)); print('harmonics',nj,'q %.4f omega %.4f'%tuple(r.x),'rms/amp %.2e'%(np.sqrt((r.fun**2).mean())/np.abs(Y*np.exp(r.x[0]*l)[:,None]).max()),' expected 0.6290 2.9707')
