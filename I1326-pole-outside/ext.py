import pickle,sys,numpy as np
from bvpx import *; import numpy.polynomial.chebyshev as C
def extend(q,K,N,b,xm,deg=9,x0=.55):
    n=q[0]; xo=q[6] if len(q)>6 else 1.; o=BVP(*q[:5],xm=xo); B=BVP(n,K,N,b,xm=xm); U0,u0,D=q[5][:3]
    def reg(t):
        V=o.eval(U0,u0,D,t); ins=B.x<=xo; X=B.interp_x(o,V); m=o.x>=x0*xo; z=lambda x:(x-(1+x0)/2*xo)/((1-x0)/2*xo); A=C.chebvander(z(o.x[m]),deg); c=np.linalg.lstsq(A,V[:,:-1][:,m].T,rcond=None)[0]
        X[:,:-1][:,~ins]=(C.chebvander(z(B.x[~ins]),deg)@c).T; return X,np.abs(A@c-V[:,:-1][:,m].T).max()
    (U,e1),(u,e2)=reg(B.tn),reg(B.kn[:-1]); return B,U,u,D,max(e1,e2)
if __name__=='__main__':
    q=pickle.load(open(sys.argv[1],'rb')); out=sys.argv[2]; K,N,b=sys.argv[3].split(','); K,N,b=int(K),int(N),float(b); w=2*np.arctanh(1/np.sqrt(q[0]+1))
    for xm in [float(x) for x in sys.argv[4].split(',')]:
        B,U,u,D,e=extend(q,K,N,b,xm); r=B.solve(U,u,D,damp=.3,maxit=12); ob=B.obs(*r[:3]); sv=None
        print('xm %.3f fit %.0e Delta %.9f %s W/w-1 %+.8f maxF %.5f'%(xm,e,r[2],r[4],ob['W']/w-1,np.abs(ob['F']).max()),['%.0e'%x for x in r[5]],flush=True)
        if not r[4]: pickle.dump((q[0],K,N,b,5,(U,u,D),xm),open(out+'_try','wb')); break
        q=(q[0],K,N,b,5,r[:3],xm); pickle.dump(q,open(out,'wb'))
