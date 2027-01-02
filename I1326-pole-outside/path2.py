"""path in Delta: hold Delta, let the amplitude lam of a source vary; lam(Delta)=0 is a DSS solution without source"""
import pickle,numpy as np,sys,time
from dss import DSS
n=float(sys.argv[1]); start=sys.argv[2]; M,N,b=int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); Dend=float(sys.argv[6]); tag=sys.argv[7]; kind=int(sys.argv[8]) if len(sys.argv)>8 else 0
n0,M0,N0,b0,r=pickle.load(open(start,'rb')); S0=DSS(n0,M0,N0,b0); S=DSS(n,M,N,b); p,R=S.regrid(S0,r[0],r[1])
src=[np.cos(S.sg)[:,None]*S.x[None,:]**2, np.sin(S.sg)[:,None]*S.x[None,:]**2, None,np.cos(S.sg)[:,None]*(S.x[None,:]==1),np.sin(S.sg)[:,None]*(S.x[None,:]==1),np.cos(S.sg)[:,None]*np.exp(-((1-S.x[None,:])/0.1)**2),np.sin(S.sg)[:,None]*np.exp(-((1-S.x[None,:])/0.1)**2)][kind]
q=S.newton(p,R,r[2],0.,src,maxit=15,damp=0.3); print("start",q[2],q[3],q[4],q[5][-1],flush=True); ph,R,Del,lam=q[:4]; prev=None; h=float(sys.argv[9])*0.05; t=time.time(); w=2*np.arctanh(1/np.sqrt(n+1)); found=0; log=[]
SG=float(sys.argv[9])
while SG*(Dend-Del)>0:
    D2=Del+h
    if prev is not None: f=h/(Del-prev[2]); g0=(ph+f*(ph-prev[0]),R+f*(R-prev[1]),lam+f*(lam-prev[3]))
    else: g0=(ph,R,lam)
    q=S.newton(g0[0],g0[1],D2,g0[2],src,maxit=8)
    if not q[4] or np.abs(q[0]-ph).max()>0.5:
        h/=2
        if abs(h)<1e-4: print('stuck at',Del); break
        continue
    nit=len(q[5]); print('D %.4f lam %+.5e amp %.4f Rmax %.3f W/w-1 %+.5f maxg %.4f it %d t %.0f'%(D2,q[3],np.abs(q[0][:,0]).max(),q[1].max(),S.area(q[0],q[1],D2)/w-1,np.abs(S.cone(q[0],q[1],D2)[0]).max(),nit,time.time()-t),flush=True)
    log.append((D2,q[3]))
    if lam*q[3]<0 and prev is not None:
        f=lam/(lam-q[3]); z=S.newton(ph+f*(q[0]-ph),R+f*(q[1]-R),Del+f*h)
        if z[4]:
            found+=1; print('*** solution without source: Delta %.8f res %.1e W/w-1 %.6f'%(z[2],z[5][-1],S.area(*z[:3])/w-1),flush=True); pickle.dump((n,M,N,b,z[:3]),open('%s_%d.pkl'%(tag,found),'wb'))
    prev=(ph,R,Del,lam); ph,R,lam=q[0],q[1],q[3]; Del=D2
    pickle.dump((n,M,N,b,(ph,R,Del)),open(tag+"_last.pkl","wb"))
    if nit<=5: h=SG*min(abs(h)*1.4,0.15)
