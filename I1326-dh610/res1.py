import sympy as sp, jets
from jets import *
jets.AEQ[0]=sig*(K(0)**2*A(0)+K(0)*Fj(1)-Fj(0)*K(1))
a0,k0,k1,f0,f1=A(0),K(0),K(1),Fj(0),Fj(1)
p=f1+k0*a0
g=A(1)+sig*k0*f0
eps=ds(g)
dk=D(p)-g*k0
p_s=ds(p); p_ss=ds(p_s)
z0=Z(0); 
rho1=D(dk)-g*k1-((1+e)*p_s+2*e*s*p_ss+2*e*s*(eps*z0+H*p_s))
e1=e/(1-e)
dS=2*k0*dk+4*e*s*z0*p_s
Sp=k0**2+2*e*s*z0**2
rho2=eps+2*e1*(eps+s*ds(eps))-(dS/2+2*e1*s*(eps*(Sp/2-H)+H*(dS/2-eps)))
import pickle
r1=sp.expand(sp.together(rho1)); 
r1=sp.factor_terms(r1)
print('rho1 done')
def show(r):
    r=sp.expand(sp.cancel(sp.together(r)))
    return r
R1=show(rho1); print('rho1 terms',len(R1.args))
R2=show(rho2); print('rho2 terms',len(R2.args))
pickle.dump((R1,R2),open('res1.pkl','wb'))
# test-eq jets
tj=[v for v in (R1,R2) ]
for nm,R in (('rho1',R1),('rho2',R2)):
    Tfree=[v for v in R.free_symbols if str(v)[0]=='T']
    print(nm,'T symbols',sorted(map(str,Tfree)))
    Rno=R.subs({v:0 for v in Tfree})
    print(nm,'with tau=0:',len(sp.expand(Rno).args),'terms')
    print(sp.factor(Rno) if len(sp.expand(Rno).args)<40 else sp.collect(sp.expand(Rno),[e]) .as_ordered_terms()[:0])
