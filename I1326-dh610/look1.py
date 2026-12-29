import sympy as sp, pickle
from jets import *
R1,R2=pickle.load(open('res1.pkl','rb'))
for nm,R in (('rho1',R1),('rho2',R2)):
    Tfree=[v for v in R.free_symbols if str(v)[0]=='T']
    Rt=sp.expand(R)
    t=sum(Rt.coeff(v)*v for v in Tfree)
    rest=sp.expand(Rt-t)
    print(nm,'tau part:',sp.factor(t))
    P=sp.Poly(rest,*[v for v in rest.free_symbols if v not in (e,s)])
    # group by monomial
    for mon,co in P.terms():
        print('  ',mon and [str(v)+('^%d'%q if q>1 else '') for v,q in zip(P.gens,mon) if q],sp.factor(co))
