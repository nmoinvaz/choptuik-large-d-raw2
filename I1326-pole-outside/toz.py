import pickle,sys,numpy as np
from curve2 import *
f=sys.argv[1]; q=pickle.load(open(f,'rb')); n,K,N,b=q[:4]; B=B2(n,K,N,b); U,u,D=q[5][:3]; U,u=U.copy(),u.copy(); l=np.array([q[6],q[7]]); srcs=sources(B,0.1); w=2*np.arctanh(1/np.sqrt(n+1)); zero=np.zeros((K,N+2))
print('from',D,l)
# keep direction, Delta and |l| free along: shrink l in steps with Delta free
al=np.arctan2(l[1],l[0]); m=np.hypot(*l); p=np.array([D,*l]); fac=1.; df=0.2
for it in range(60):
    f2=max(0,fac-df); t=l*f2
    # unknown: D, and the component of l across its direction is free; along the direction prescribed
    ca,sa=np.cos(al),np.sin(al)
    row=(zero,(0,ca,sa),lambda uu,pp:ca*pp[1]+sa*pp[2]-m*f2)
    row2=(zero,(0,-sa,ca),lambda uu,pp:-sa*pp[1]+ca*pp[2])
    r=B.newton(U,u,p,(0,1,2),srcs,[row,row2],maxit=12,damp=0.3)
    if r[3]: U,u,p=r[:3]; fac=f2; ob=B.obs(U,u,p[0]); print('fac %.3f D %.5f W/w-1 %+.6f R %.3f amp %.4f maxF %.4f'%(fac,p[0],ob['W']/w-1,U[:,-1].max(),np.abs(U[:,0]).max(),np.abs(ob['F']).max()),flush=True); df*=1.3
    else: df/=2
    if fac==0: pickle.dump((n,K,N,b,5,(U,u,p[0])),open(sys.argv[2],'wb')); print('ZERO'); break
    if df<1e-3: print('stuck'); break
