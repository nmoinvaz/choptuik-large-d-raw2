import numpy as np,sympy as sp
# Christodoulou's autonomous system as I remember it (1994, k-self-similar): to be read in the paper
k,a,t,m=sp.symbols('k alpha theta m')
A=a*((t+k)**2+(1-k**2)*(1-a)); T=k*a*(k*t-1)+t*((t+k)**2-(1+k**2))
for k2 in (sp.Rational(1,3),sp.Rational(1,4),sp.Rational(1,2)):
    kk=sp.sqrt(k2); sol=sp.solve([sp.expand(1*((t+k)**2+(1-k**2)*(1-a)).subs(k,kk)),sp.expand(T.subs(k,kk))],[a,t],dict=True); print('k^2',k2,[(sp.nsimplify(sp.simplify(s[a])),sp.simplify(s[t])) for s in sol])
    for i in range(len(sol)):
        for j in range(i):
            P,Q=sol[i],sol[j]; 
            lam=sp.Rational(1,3); pt={a:P[a]+lam*(Q[a]-P[a]),t:P[t]+lam*(Q[t]-P[t])}; v=(A.subs(k,kk).subs(pt),T.subs(k,kk).subs(pt)); cr=sp.N(v[0]*(Q[t]-P[t])-v[1]*(Q[a]-P[a]),12); print('   line',j,i,'cross product',cr)
