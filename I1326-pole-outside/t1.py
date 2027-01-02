import pickle,numpy as np,time
from dss import DSS; from bvp import *
n,M,N,b,r=pickle.load(open('sol1_D4.pkl','rb')); S=DSS(n,M,N,b); w=2*np.arctanh(1/np.sqrt(3))
for K,N,b in ((12,48,2.),(20,64,2.),(24,80,2.5)):
    t=time.time(); B=BVP(2,K,N,b); U,u=from_dss(B,S,*r); q=B.solve(U,u,r[2],verbose=(K==12)); o=B.obs(q[0],q[1],q[2]); print(K,N,b,'Delta %.10f'%q[2],q[4],'W/w-1 %.7f'%(o['W']/w-1),'max g %.6f maxF %.5f'%(np.abs(o['g']).max(),np.abs(o['F']).max()),[float('%.0e'%h) for h in q[5]],'t %.1f'%(time.time()-t),flush=True)
pickle.dump((2,K,N,b,5,q[:3]),open('b1_D4.pkl','wb'))
