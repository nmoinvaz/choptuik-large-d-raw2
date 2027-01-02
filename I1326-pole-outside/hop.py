"""from a low-source state: fixed Delta, smooth source, solve for lam; then secant in Delta to lam=0"""
import pickle,numpy as np,sys,time
from dss import DSS
a=sys.argv; r0=pickle.load(open(a[1],'rb')); M,N,b=int(a[2]),int(a[3]),float(a[4]); al=np.deg2rad(float(a[5])); wd=float(a[6]); out=a[7]; n=r0[0]
S0=DSS(*r0[:4]); S=DSS(n,M,N,b); ph,R=S.regrid(S0,r0[4][0],r0[4][1]); D=r0[4][2]; w=2*np.arctanh(1/np.sqrt(n+1)); t=time.time()
src=np.cos(S.sg-al)[:,None]*np.exp(-((1-S.x[None,:])/wd)**2)
q=S.newton(ph,R,D,0.,src,maxit=14,damp=0.5); print('al',a[5],'D %.5f lam %+.4e ok %s W/w-1 %+.6f amp %.4f Rmax %.3f'%(D,q[3],q[4],S.area(q[0],q[1],D)/w-1,np.abs(q[0][:,0]).max(),q[1].max()),[float('%.1e'%h) for h in q[5]],'t %.0f'%(time.time()-t),flush=True)
if q[4]:
    z=S.newton(q[0],q[1],D,maxit=15,damp=0.5); print('  free Delta: %.8f ok %s W/w-1 %+.6f'%(z[2],z[4],S.area(*z[:3])/w-1),[float('%.1e'%h) for h in z[5]],'t %.0f'%(time.time()-t),flush=True)
    if z[4]: pickle.dump((n,M,N,b,z[:3]),open(out,'wb'))
