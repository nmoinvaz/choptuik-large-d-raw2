import pickle,numpy as np,scipy.optimize as so
S,Y=pickle.load(open('width.pkl','rb')); l=np.log(S)
def res(x,deg,m):
    q,om=x; A=np.array([S**d*f(om*l) for d in range(deg+1) for f in (np.cos,np.sin)]).T[m]; y=(Y*np.exp(q*l)[:,None])[m]; s,*_=np.linalg.lstsq(A,y,rcond=None); return (A@s-y).ravel()
for deg,m in ((0,S<.06),(1,S<.2),(1,S<.1),(2,S<.2)):
    r=so.least_squares(res,(.65,2.95),args=(deg,m),xtol=1e-14,ftol=1e-14); print('power corrections',deg,'widths up to %.3f'%S[m].max(),'q %.4f omega %.4f rms %.1e'%(*r.x,np.sqrt((r.fun**2).mean())),' expected 0.6290 2.9707')
