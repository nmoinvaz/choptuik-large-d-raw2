"""Newton until the residual stops falling (my old stop at 1e-10 is too weak for solution 2: a period held 0.1 percent off passes it)"""
import pickle,sys,numpy as np
from ext import extend; from bvpx import *; from sig import tail
f=sys.argv[1]; q=pickle.load(open(f,'rb')); w=2*np.arctanh(1/np.sqrt(q[0]+1))
for g in sys.argv[2:]:
    K,N,b,xm=g.split(',');K,N,b,xm=int(K),int(N),float(b),float(xm)
    if (K,N,b)==tuple(q[1:4]) and abs(q[6]-xm)<1e-12: B=BVP(q[0],K,N,b,xm=xm); U,u,D=q[5][:3]
    else: B,U,u,D,e=extend(q,K,N,b,xm)
    D0=D; h=[]
    for it in range(14):
        r=B.solve(U,u,D,damp=.2,maxit=2,tol=1e-16); h+=[r[5][0]]; 
        if it>1 and h[-1]<1e-11 and h[-1]>.3*h[-2]: break
        U,u,D=r[:3]
    ob=B.obs(U,u,D); print(f,'D=%g'%(q[0]+2),g,'from %.7f to %.9f 100(W/w-1) %+.5f p %.5f tail %.1e'%(D0,D,100*(ob['W']/w-1),q[0]*D/4/ob['W'],tail(B,u)),'residuals',['%.0e'%x for x in h],flush=True)
    q=(q[0],K,N,b,5,(U,u,D),xm)
pickle.dump(q,open(f.replace('.pkl','_p.pkl'),'wb'))
