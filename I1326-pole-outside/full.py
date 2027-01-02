import pickle,sys,numpy as np
from curve2 import *
q=pickle.load(open(sys.argv[1],'rb')); n,K,N,b=q[:4]; B=B2(n,K,N,b); U,u,D=q[5][:3]; w=2*np.arctanh(1/np.sqrt(n+1)); srcs=sources(B,0.1)
for dm in (0.4,0.1,0.03):
    r=B.newton(U.copy(),u.copy(),(D,0.,0.),(0,),srcs,[],maxit=40 if dm<.4 else 15,damp=dm); ob=B.obs(r[0],r[1],r[2][0]); print('damp',dm,'D %.6f'%r[2][0],r[3],['%.1e'%x for x in r[4][::3]],'W/w-1 %+.6f maxF %.4f R %.3f'%(ob['W']/w-1,np.abs(ob['F']).max(),r[0][:,-1].max()),flush=True)
    if r[3]: pickle.dump((n,K,N,b,5,(r[0],r[1],r[2][0])),open(sys.argv[2],'wb')); break
