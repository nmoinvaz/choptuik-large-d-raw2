from ev2 import *
S=Set(4)
def bt(p,a1,C,S=S):
    x=S.k/S.n
    bs=(S.d8**p*(1+a1*x)**(p/2)+(C*S.k/S.n**1.5)**p)**(1/p)
    return np.log(S.d/bs)
args=('own','w',0.0,2.0,2.0,1.0,1.0,6,5,3,1.0,2.0)
base,xs,k0,c,c3,c2,pv,I,J,L,st,sl=args
tm=tset(I,J,L,st,sl); u,v,e=basis_vars(S,c,c2,pv,c3,k0,xs); P=T(u,v,e,tm)
res=[]
for p,a1,C in itertools.product((1.,1.5,2.,3.,4.,8.),(0,3.5,7,14),(12.,14.,15.,16.,18.)):
    t=bt(p,a1,C); co=np.linalg.lstsq(P,t,rcond=1e-13)[0]; r=100*(P@co-t); res.append((abs(r).max(),p,a1,C))
res.sort()
for r in res[:12]: print(r)
print("own",[r for r in res if 0])
