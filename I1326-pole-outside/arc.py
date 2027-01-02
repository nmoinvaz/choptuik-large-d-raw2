"""pseudo-arclength path of (phi,R,Delta,lam) with a smooth source cos(s-alpha)exp(-((1-x)/w)^2) at the light cone; every sign change of lam is a DSS solution"""
import pickle,numpy as np,sys,time,scipy.linalg as sl
from dss import DSS
a=sys.argv; n=float(a[1]); start=a[2]; M,N,b=int(a[3]),int(a[4]),float(a[5]); al=np.deg2rad(float(a[6])); width=float(a[7]); tag=a[8]; sgn=float(a[9]); Dlim=float(a[10]); tmax=float(a[11]); nmax=int(a[12]) if len(a)>12 else 1
n0,M0,N0,b0,r=pickle.load(open(start,'rb')); S0=DSS(n0,M0,N0,b0); S=DSS(n,M,N,b); p,R=S.regrid(S0,r[0],r[1]); r=S.newton(p,R,r[2]); print('start',r[2],r[4],flush=True)
src=np.cos(S.sg-al)[:,None]*np.exp(-((1-S.x[None,:])/width)**2); nv=S.M*(S.N+1); ws=np.sin(S.sg); w=2*np.arctanh(1/np.sqrt(n+1))
def unpack(z): return z[:nv].reshape(S.M,-1),z[nv:nv+S.M],z[-2],z[-1]
def F(z):
    ph,R,D,l=unpack(z); E,ER=S.resid(ph,R,D,l,src); return np.concatenate([E.ravel(),ER,[ws@ph[:,0]/S.M]])
def J(z):
    ph,R,D,l=unpack(z); A=S.jac(ph,R,D); m=nv+S.M+2; B=np.zeros((m,m)); B[:m-2,:m-1]=A[:-1]; B[:nv,-1]=-src.ravel(); B[m-2,np.arange(S.M)*(S.N+1)]=ws/S.M; return B
sc=np.concatenate([np.ones(nv)/nv,np.ones(S.M)/S.M,[1.,1.]])   # weights of the arclength
z=np.concatenate([r[0].ravel(),r[1],[r[2],0.]]); tvec=np.zeros(len(z)); tvec[-2]=sgn; h=0.05; t0=time.time(); found=0
def tangent(z,told):
    B=J(z); B[-1]=told*sc; e=np.zeros(len(z)); e[-1]=1; t=sl.solve(B,e,overwrite_a=True,check_finite=False); return t/np.sqrt((t*t*sc).sum())
tv=tangent(z,tvec)
while time.time()-t0<tmax and 1<z[-2]<Dlim:
    y=z+h*tv; ok=False
    for it in range(7):
        f=np.concatenate([F(y),[((y-z)*tv*sc).sum()-h]]); nr=np.abs(f).max()
        if not np.isfinite(nr) or nr>50: break
        if nr<1e-9 or (it>2 and nr<1e-7): ok=True; break
        B=J(y); B[-1]=tv*sc; y=y+sl.solve(B,-f,overwrite_a=True,check_finite=False)
    if not ok: 
        h/=2
        if h<1e-5: print('stuck'); break
        continue
    tn=tangent(y,tv); cosang=(tn*tv*sc).sum()
    if cosang<0.9 and h>2e-3: h/=2; continue
    ph,R,D,l=unpack(y); print('D %.4f lam %+.4e amp %.4f R %.3f..%.3f W/w-1 %+.5f maxg %.4f h %.3f t %.0f'%(D,l,np.abs(ph[:,0]).max(),R.min(),R.max(),S.area(ph,R,D)/w-1,np.abs(S.cone(ph,R,D)[0]).max(),h,time.time()-t0),flush=True)
    if z[-1]*l<0:
        f=z[-1]/(z[-1]-l); q=z+f*(y-z); pp=unpack(q); s=S.newton(pp[0],pp[1],pp[2])
        if s[4]:
            found+=1; print('*** zero: Delta %.8f res %.1e W/w-1 %.6f'%(s[2],s[5][-1],S.area(*s[:3])/w-1),flush=True); pickle.dump((n,M,N,b,s[:3]),open('%s_%d.pkl'%(tag,found),'wb'))
            if found>=nmax: break
    z,tv=y,tn; h=min(h*1.3,0.2) if it<=4 else h
