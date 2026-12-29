from ev2 import *
import pickle,time
from scipy.optimize import linprog
import sys; sys.path.insert(0,'solver/proof'); import la
S=Set(4,150)
res=pickle.load(open('~/outallform/scratch/refine2.pkl','rb'))
f,nt,args,p,_=res[0]
base,xs,vs,k0,c,c3,c2,pv,I,J,L,st,sl=args; c,c3,c2,pv=p
tm=tset(I,J,L,st,sl); t=basetarget(S,base); u,v,e=basis_vars(S,c,c2,pv,c3,k0,xs,vs); P=T(u,v,e,tm)
print(P.shape)
t0=time.time()
m,nv=P.shape
cvec=np.zeros(nv+1); cvec[-1]=1
A=np.vstack([np.hstack([P,-np.ones((m,1))]),np.hstack([-P,-np.ones((m,1))])]); b=np.concatenate([t,-t])
r=linprog(cvec,A_ub=A,b_ub=b,bounds=[(None,None)]*nv+[(0,None)],method="highs")
print("LP minimax worst %",100*r.x[-1],time.time()-t0)
co=r.x[:nv]; print("check",100*abs(P@co-t).max())
t0=time.time()
for it in (30,100,300):
    co2=lawson(P,t,it); print("lawson",it,100*abs(P@co2-t).max(),time.time()-t0)
w=np.ones(m)
t0=time.time()
x=la.lstsq(P,t,cov=False).x; print("la time",time.time()-t0,100*abs(P@x-t).max())
