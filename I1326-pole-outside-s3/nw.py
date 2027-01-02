"""plain Newton (not monotone) from a state, same or other grid past the cone"""
import pickle,sys,numpy as np,time
from ext import extend; from bvpx import *; from sig import tail
q=pickle.load(open(sys.argv[1],'rb')); out=sys.argv[2]; K,N,b,xm=sys.argv[3].split(','); K,N,b,xm=int(K),int(N),float(b),float(xm); dm=float(sys.argv[4]); mx=int(sys.argv[5]); sh=float(sys.argv[6]) if len(sys.argv)>6 else 0.
w=2*np.arctanh(1/np.sqrt(q[0]+1))
if (K,N,b)==tuple(q[1:4]) and abs(q[6]-xm)<1e-12: B=BVP(q[0],K,N,b,xm=xm); U,u,D=q[5]
else: B,U,u,D,e=extend(q,K,N,b,xm); print('fit %.0e'%e)
t0=time.time(); D+=sh; hist=[]
for it in range(mx):
    r=B.solve(U,u,D,damp=dm,maxit=2); U2,u2,D2=r[:3]; ob=B.obs(U2,u2,D2); print(it,'res %.1e -> D %.8f step %.1e 100(W/w-1) %+.5f maxF %.4f t %.0f'%(r[5][0],D2,np.abs(u2-u).max(),100*(ob['W']/w-1),np.abs(ob['F']).max(),time.time()-t0),flush=True); U,u,D=U2,u2,D2
    if r[4]: pickle.dump((q[0],K,N,b,5,(U,u,D),xm),open(out,'wb')); print('CONVERGED',sys.argv[3],'D %.9f 100(W/w-1) %+.6f res %.1e tail %.1e'%(D,100*(ob['W']/w-1),r[5][-1],tail(B,u))); break
    if not np.isfinite(r[5][-1]): break
