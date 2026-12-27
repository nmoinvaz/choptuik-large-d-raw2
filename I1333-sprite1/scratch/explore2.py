import sympy as sp
x,n,c,p,m,pt,mt,px,mx,eta=sp.symbols("x n c p m p_t m_t p_x m_x eta")
eqp=sp.Eq(x*(x-c)*px+x*pt, c*(eta*p-p+n/2*(p+m)))
eqm=sp.Eq(x*(x+c)*mx+x*mt, c*(m-eta*m-n/2*(p+m)))
sol=sp.solve([eqp,eqm],[px,mx],dict=True)[0]
y=p-m; s=sp.sqrt(n)*(p+m); yt=pt-mt; st=sp.sqrt(n)*(pt+mt); yx=sol[px]-sol[mx]; sx=sp.sqrt(n)*(sol[px]+sol[mx])
Ly=yt+x*yx; Ls=st+x*sx
yy,ss=sp.symbols("yy ss")
# express in y, sigma: p=(y+s/sqrt n)/2, m=(s/sqrt n - y)/2
sub={p:(yy+ss/sp.sqrt(n))/2, m:(ss/sp.sqrt(n)-yy)/2}
# Ly - ?: print simplified in terms of yx,sx symbols
YX,SX=sp.symbols("YX SX")
# Use unknown yx,sx as the derivatives: from definitions yx=px-mx...
r1=sp.simplify((x*(Ly-yt) ).subs(sub)); 
print("x*x*y_x =",sp.factor(sp.simplify((x*x*yx).subs(sub))))
print("x*x*s_x =",sp.factor(sp.simplify((x*x*sx).subs(sub))))
print("----")
for name,cand in (("L s = c(x y_x + (eta-1) y)", c*(x*yx+(eta-1)*y)),("x L s = c(x y_x+(eta-1)y)",None)):
    if cand is None: continue
    print(name, sp.simplify(Ls-cand))
print(sp.simplify(x*Ls-c*(x*yx+(eta-1)*y)))
print(sp.simplify(Ls-c*(x*yx+(eta-1)*y)/ x))
print(sp.simplify(Ls*sp.sqrt(n)**0 - c*(x*yx+(eta-1)*y)*sp.sqrt(n)))
print("==== search")
import random, itertools
vals={x:0.7,n:8,c:0.9,p:0.31,m:-0.22,pt:0.17,mt:-0.41,eta:0.13}
f=lambda e: float(e.subs(vals))
LS=f(Ls); YX_=f(yx); Y_=f(y); S_=f(s); SX_=f(sx); Lyv=f(Ly)
X=0.7;C=0.9;ETA=0.13;N=8
for k in range(-2,4):
  for a,b in itertools.product((1,-1,2,0.5),(1,-1,2,0.5)):
    for pre in (1,1/N,N, N**0.5, N**-0.5):
      v=LS-pre*C*X**k*(a*X*YX_+b*(ETA-1)*Y_)
      if abs(v)<1e-9: print("match k",k,a,b,pre)
