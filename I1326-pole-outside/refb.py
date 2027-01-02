import pickle,sys,numpy as np
from bvp import *
f,out=sys.argv[1:3]; n,K,N,b,st,q=pickle.load(open(f,'rb')); o=BVP(n,K,N,b,st)
for a in sys.argv[3:]:
    p=a.split(','); K,N,b=int(p[0]),int(p[1]),float(p[2]); n2=float(p[3]) if len(p)>3 else n; B=BVP(n2,K,N,b); U,u=B.regrid(o,*q[:3]); q=B.solve(U,u,q[2],damp=0.3,maxit=25); ob=B.obs(*q[:3]); w=2*np.arctanh(1/np.sqrt(n2+1))
    print('D=%g'%(n2+2),K,N,b,'Delta %.9f ok %s %.0e (%d it) W/w-1 %+.7f maxg %.5f maxF %.5f amp %.5f R %.4f..%.4f rest %.3f'%(q[2],q[4],q[5][-1],len(q[5]),ob['W']/w-1,np.abs(ob['g']).max(),np.abs(ob['F']).max(),np.abs(q[0][:,0]).max(),q[0][:,-1].min(),q[0][:,-1].max(),ob['rest']),flush=True)
    if not q[4]: break
    o=B; n=n2; pickle.dump((n,K,N,b,5,q[:3]),open(out,'wb'))
