import sympy as sp
n=sp.symbols('n',positive=True)
a,c,R0,F0,H0=sp.symbols('a c R0 F0 H0')
s2=sp.sqrt(2)
eq2=F0*a*c + s2*H0*a*n + s2*H0*c*n + R0*a*c*n - R0*a*n + R0*c*n
sol=sp.solve([F0*(-1)+2*s2*H0+R0*a, F0+2*s2*H0+R0*c],[F0,H0],dict=True)[0]
print(sol)
rel=2*a*c-n*a+n*c-4*n
e2=sp.simplify(eq2.subs(sol))
print(sp.factor(e2), sp.simplify(sp.rem(sp.numer(sp.together(e2)),rel,c)))
