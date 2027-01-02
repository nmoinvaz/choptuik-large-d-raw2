"""continue a solution in the dimension"""
import pickle,sys,numpy as np
from ext import extend
from bvpx import *
from qexp import q_of
q=pickle.load(open(sys.argv[1],'rb')); tag=sys.argv[2]; K,N,b=sys.argv[3].split(','); K,N,b=int(K),int(N),float(b); xm=float(sys.argv[4]); stops=[float(x) for x in sys.argv[5].split(',')]
B,U,u,D,e=extend(q,K,N,b,xm); n=q[0]; dn=.1; r=B.solve(U,u,D,damp=.3); U,u,D=r[:3]; print('start',n+2,D,r[4],flush=True); prev=None
for s in stops:
    while n<s-2-1e-9:
        n2=min(s-2,n+dn); B=BVP(n2,K,N,b,xm=xm); 
        g=(U,u,D) if prev is None else tuple(x+(n2-n)/(n-prev[3])*(x-y) for x,y in zip((U,u,D),prev[:3]))
        r=B.solve(*g,damp=.3,maxit=10)
        if r[4]: prev=(U,u,D,n); U,u,D=r[:3]; n=n2; dn=min(dn*1.4,.25)
        else:
            dn/=2
            if dn<1e-3: print('stuck at',n+2); sys.exit()
    w=2*np.arctanh(1/np.sqrt(n+1)); ob=B.obs(U,u,D); x=q_of(B,U,u,D); print('D %g Delta %.6f w %.4f 100(W/w-1) %+.4f  int(1-n mu)/(1-mu) - W = %.1e  p=q+1 %.5f  (D-2)Delta/(4W) %.5f maxF %.4f rest %.3f'%(n+2,D,w,100*(ob['W']/w-1),x[1]-ob['W'],x[0]+1,n*D/4/ob['W'],np.abs(ob['F']).max(),ob['rest']),flush=True); pickle.dump((n,K,N,b,5,(U,u,D),xm),open('%s_D%g.pkl'%(tag,n+2),'wb'))
