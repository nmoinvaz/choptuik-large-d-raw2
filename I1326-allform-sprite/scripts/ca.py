from ev2 import *
from refine3 import lpfit
import pickle
from scipy.optimize import minimize
S=Set(4,150)
out=pickle.load(open('~/outallform/scratch/refine3.pkl','rb'))
f,nt,args,p,_=out[0]
base,xs,vs,k0,c,c3,c2,pv,I,J,L,st,sl=args
tm=tset(I,J,L,st,sl)
def ob(q):
    c,c3,c2,pv,C,a1=q
    if min(c,c3,pv)<=0.05 or c2<0 or a1<-0.9 or C<=1: return 1e3
    t=np.log(S.d/np.sqrt(S.d8**2*(1+a1*S.k/S.n)+(C*S.k/S.n**1.5)**2))
    u,v,e=basis_vars(S,c,c2,pv,c3,k0,xs,vs); P=T(u,v,e,tm); return lpfit(P,t)[1]
q0=list(p)+[15.,7.]
print("start",ob(q0))
r=minimize(ob,q0,method="Nelder-Mead",options=dict(xatol=2e-3,fatol=1e-7,maxiter=250)); print(r.fun,r.x)
