import sympy as sp
tau,u,e=sp.symbols('tau u e'); e1=e/(1-e); eps_=sp.symbols('eps_')
Y,Z,E,c=[sp.Function(n)(tau,u) for n in 'YZEc']; eta=sp.Function('eta')(tau)
def F(Y,Z,E,c):
    Q=Y**2+e*u*Z**2; D=lambda f:sp.diff(f,u)
    return [Y+2*u*D(Y)+sp.diff(Y,tau)-c*(Z+e*(Z+2*u*D(Z)+u*E*Z)),
            2*Z+2*u*D(Z)+sp.diff(Z,tau)-c*(2*D(Y)+E*Y),
            E+2*e1*(E+u*D(E))-(Q/2+e1*u*E*(Q/2-E)),
            2*D(c)-c*E]
# relabel direction
Ly=lambda f,p: p*f+2*u*sp.diff(f,u)+sp.diff(f,tau)
dY=-eta*Ly(Y,1); dZ=-eta*Ly(Z,2); dE=-eta*Ly(E,2)
dc=-eta*(2*u*sp.diff(c,u)+sp.diff(c,tau))+c*(eta-sp.diff(eta,tau))
# linearize
X=[Y,Z,E,c]; dX=[dY,dZ,dE,dc]
lin=[]
Fe=F(*[x+eps_*d for x,d in zip(X,dX)])
lin=[sp.diff(f,eps_).subs(eps_,0).doit() for f in Fe]
# rules
Fb=F(Y,Z,E,c)
rY=sp.solve(Fb[0],sp.diff(Y,tau))[0]; rZ=sp.solve(Fb[1],sp.diff(Z,tau))[0]
rE=sp.solve(Fb[2],sp.diff(E,u))[0]; rc=sp.solve(Fb[3],sp.diff(c,u))[0]
def red(ex):
    for it in range(30):
        ch=False
        for D in list(ex.atoms(sp.Derivative)):
            f=D.expr; vars_=dict(D.variable_count)
            nt=vars_.get(tau,0); nu=vars_.get(u,0)
            if f==Y and nt>=1: base=rY; rest=[(tau,nt-1),(u,nu)]
            elif f==Z and nt>=1: base=rZ; rest=[(tau,nt-1),(u,nu)]
            elif f==E and nu>=1: base=rE; rest=[(tau,nt),(u,nu-1)]
            elif f==c and nu>=1: base=rc; rest=[(tau,nt),(u,nu-1)]
            else: continue
            new=base
            for v,n in rest:
                if n: new=sp.diff(new,v,n)
            ex=ex.xreplace({D:new}); ch=True
        if not ch: break
    return ex
for i,l in enumerate(lin):
    r=sp.simplify(sp.expand(red(l)))
    print(i+1,r)
