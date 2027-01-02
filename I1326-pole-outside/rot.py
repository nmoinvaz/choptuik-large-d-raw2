"""fixed Delta, source on the light-cone row only, phase al turned step by step: lam(al); then other Delta"""
import pickle,numpy as np,sys,time
from dss import DSS
a=sys.argv; r0=pickle.load(open(a[1],'rb')); M,N,b=int(a[2]),int(a[3]),float(a[4]); n=r0[0]; sg=float(a[5]); Dl=[float(x) for x in a[6].split(',')]; out=a[7]
S0=DSS(*r0[:4]); S=DSS(n,M,N,b); ph0,R0=S.regrid(S0,r0[4][0],r0[4][1]); D0=r0[4][2]; w=2*np.arctanh(1/np.sqrt(n+1)); t=time.time()
def src(al): return np.cos(S.sg-np.deg2rad(al))[:,None]*(S.x[None,:]==1)
q=S.newton(ph0,R0,D0,-1.3e-5,src(90.),maxit=12); print('start',q[2],q[3],q[4],flush=True); base=(q[0],q[1],q[3]); Dc=D0
for D in Dl:
    while abs(Dc-D)>1e-9:
        D1=Dc+np.clip(D-Dc,-0.08,0.08); q=S.newton(base[0],base[1],D1,base[2],src(90.),maxit=12); base=(q[0],q[1],q[3]); Dc=D1
    print('D',D,'al 90 lam %+.4e'%base[2],q[4],'W/w-1 %+.6f'%(S.area(q[0],q[1],D)/w-1),'t %.0f'%(time.time()-t),flush=True)
    p=base; al=90.; st=8.; pal=None
    while abs(al-90)<175 and st>0.5:
        a2=al+sg*st; l0=p[2]
        q=S.newton(p[0],p[1],D,p[2],src(a2),maxit=7)
        if not q[4] or np.abs(q[0]-p[0]).max()>0.4: st/=2; continue
        al=a2; p=(q[0],q[1],q[3]); print('   al %.1f lam %+.4e 1/lam %+.3e W/w-1 %+.6f amp %.4f t %.0f'%(al,q[3],1/q[3],S.area(q[0],q[1],D)/w-1,np.abs(q[0][:,0]).max(),time.time()-t),flush=True)
        pickle.dump((n,M,N,b,(q[0],q[1],D),q[3],al),open(out,'wb'))
