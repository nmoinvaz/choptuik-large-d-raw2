import sympy as sp
x,n,c,p,m,pt,mt,px,mx=sp.symbols("x n c p m p_t m_t p_x m_x")
q=((x-c)*p**2+(x+c)*m**2)/x; cx=c*q/x
# my claimed system
eqp=sp.Eq(x*(x-c)*px+x*pt, c*(q*p-p+n/2*(p+m)))
eqm=sp.Eq(x*(x+c)*mx+x*mt, c*(m-q*m-n/2*(p+m)))
sol=sp.solve([eqp,eqm],[px,mx],dict=True)[0]
y=p-m; s=sp.sqrt(n)*(p+m); yt=pt-mt; st=sp.sqrt(n)*(pt+mt); yx=sol[px]-sol[mx]; sx=sp.sqrt(n)*(sol[px]+sol[mx])
xi=x/sp.sqrt(n)
# xi d_xi = x d_x
Ly=yt+x*yx; Ls=st+x*sx
eta=q
print(sp.simplify(Ly*xi - (c*s + c/n*(x*sx+(eta-1)*s))))
print(sp.simplify(Ly - (c*s/xi + c/n*(x*sx+(eta-1)*s)/xi)))
