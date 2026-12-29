import sympy as sp, itertools
e,s=sp.symbols('e s',positive=True)
k0,k1,z0,z1,H=sp.symbols('k0 k1 z0 z1 H')
a=2*e/(1-e)/1
a=sp.simplify(2*e/(1-e))
Sp=k0**2+2*e*s*z0**2
dsH=(Sp/2-(1+a)*H+a*s*H*(Sp/2-H))/(a*s)
dsk0=z1-H*k0
dsz0=(k1-(1+e)*z0-2*e*s*H*z0)/(2*e*s)
# unknown F(k0,z0,H,s): ansatz
mons=[]
x=s*H
for pw in range(3):
    for m in [H,z0,k0**2,s*z0**2]:
        mons.append(x**pw*m)
cs=sp.symbols('c0:%d'%len(mons))
F=k0*sum(c*m for c,m in zip(cs,mons))
# D(dsH) : D k0=k1, D z0=z1, D H=F
DdsH=sp.diff(dsH,k0)*k1+sp.diff(dsH,z0)*z1+sp.diff(dsH,H)*F
# (ds+H)F : F depends on k0,z0,H,s
dsF=sp.diff(F,k0)*dsk0+sp.diff(F,z0)*dsz0+sp.diff(F,H)*dsH+sp.diff(F,s)
res=sp.together(DdsH-dsF-H*F)
num=sp.numer(res)
num=sp.expand(num)
P=sp.Poly(num,k0,k1,z0,z1,H,s)
eqs=P.coeffs()
sol=sp.solve(eqs,cs,dict=True)
print(sol)
for sl in sol:
    print(sp.factor(F.subs(sl)))
