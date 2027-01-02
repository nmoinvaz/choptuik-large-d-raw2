import pickle,numpy as np,sys,time
from bvp import *
a=sys.argv; n=float(a[1]); start=a[2]; K,N,b=int(a[3]),int(a[4]),float(a[5]); al=float(a[6]); wd=float(a[7]); tag=a[8]; sgn=float(a[9]); Dlim=float(a[10]); tmax=float(a[11]); nmax=int(a[12])
n0,K0,N0,b0,st0,q0=pickle.load(open(start,'rb')); o=BVP(n0,K0,N0,b0,st0); B=BVP(n,K,N,b); U,u=B.regrid(o,*q0[:3]); q=B.solve(U,u,q0[2]); print('start',q[2],q[4],flush=True)
if wd==0: prof=(B.x==1)*1.
else: prof=np.exp(-((1-B.x)/wd)**2)
src=np.cos(np.pi*B.tn-np.deg2rad(al))[:,None]*prof[None,:]; w=2*np.arctanh(1/np.sqrt(n+1)); nu=B.K*(B.N+2)
U,u,D,lam=q[0],q[1],q[2],0.; lw=1. if wd>0 else 1e6   # weight of lam^2
t0=time.time(); h=0.05; found=0
# first tangent by a small step in Delta
q=B.solve(U,u,D+sgn*1e-3,0.,src,mode='L'); tU,tu,tD,tl=(q[0]-U),(q[1]-u),sgn*1e-3,q[3]
def nrm(tU,tu,tD,tl): s=np.sqrt((tu*tu).sum()/nu+tD**2+lw*tl**2); return tU/s,tu/s,tD/s,tl/s
tU,tu,tD,tl=nrm(tU,tu,tD,tl); ns=0
while time.time()-t0<tmax and 1.5<D<Dlim:
    val=lambda uu,DD,ll:((uu-u)*tu).sum()/nu+(DD-D)*tD+lw*(ll-lam)*tl-h
    q=B.solve(U+h*tU,u+h*tu,D+h*tD,lam+h*tl,src,mode='A',maxit=7,extra=(tu/nu,tD,lw*tl,val))
    ok=q[4]
    if ok:
        n_=nrm(q[0]-U,q[1]-u,q[2]-D,q[3]-lam); cs=(n_[1]*tu).sum()/nu+n_[2]*tD+lw*n_[3]*tl
        if cs<0.95 and h>1e-3: ok=False
    if not ok:
        h/=2
        if h<1e-5: print('stuck'); break
        continue
    o_=B.obs(*q[:3]); ns+=1; pickle.dump((n,B.K,B.N,B.b,B.st,q[:3],q[3]),open("st/%s_%04d.pkl"%(tag,ns),"wb"))
    if ns%int(a[13] if len(a)>13 else 5)==0: print('D %.4f lam %+.4e amp %.4f Rmax %.3f W/w-1 %+.5f maxg %.4f maxF %.3f h %.3f t %.0f'%(q[2],q[3],np.abs(q[0][:,0]).max(),q[0][:,-1].max(),o_['W']/w-1,np.abs(o_['g']).max(),np.abs(o_['F']).max(),h,time.time()-t0),flush=True)
    if lam*q[3]<0:
        f=lam/(lam-q[3]); z=B.solve(U+f*(q[0]-U),u+f*(q[1]-u),D+f*(q[2]-D),damp=0.2)
        oz=B.obs(*z[:3]); print('*** zero near %.4f: Delta %.8f ok %s W/w-1 %.6f maxF %.4f maxg %.5f'%(D+f*(q[2]-D),z[2],z[4],oz['W']/w-1,np.abs(oz['F']).max(),np.abs(oz['g']).max()),flush=True)
        if z[4]: found+=1; pickle.dump((n,B.K,B.N,B.b,B.st,z[:3]),open('%s_%d.pkl'%(tag,found),'wb'))
        if found>=nmax: break
    tU,tu,tD,tl=n_; U,u,D,lam=q[0],q[1],q[2],q[3]
    if len(q[5])<=5: h=min(h*1.3,0.25)
