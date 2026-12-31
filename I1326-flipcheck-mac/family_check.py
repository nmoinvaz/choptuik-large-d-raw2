"""family_check.py: the family r^n = y^n y' e^(s theta), y'^2 = f(y), against the Einstein-scalar equations from the full metric in n + 2 dimensions, with numbers and exact arithmetic of derivatives; independent of reversal.py"""
import sympy as sp, sys
th,c=sp.symbols('theta chi'); Y=sp.Function('Y')(c)
def ricci(g,X):
    N=len(X); gi=g.inv(); G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[k])+sp.diff(g[d,k],X[b])-sp.diff(g[b,k],X[d])) for d in range(N))/2 for k in range(N)] for b in range(N)] for a in range(N)]
    return sp.Matrix(N,N,lambda b,k: sum(sp.diff(G[a][b][k],X[a])-sp.diff(G[a][b][a],X[k]) for a in range(N))+sum(G[a][a][d]*G[d][b][k]-G[a][k][d]*G[d][b][a] for a in range(N) for d in range(N)))
worst=0
for n in (2,3):
    s=sp.sqrt(n+1); ang=sp.symbols('u1:%d'%(n+1)); k=sp.symbols('k'); f=lambda y:y**2/(n+1)-sp.Rational(1,n-1)-k/y**(n-1)
    Yp=sp.diff(Y,c); r2=(Y**n*Yp*sp.exp(s*th))**sp.Rational(2,n); sph=[]; w=1
    for a in ang: sph.append(w); w=w*sp.sin(a)**2
    g=sp.diag(r2/((n-1)*Y**2),-r2/((n-1)*Y**2),*[r2*q for q in sph]); X=[th,c,*ang]; phi=-(th+s*sp.log(Yp))/(sp.sqrt(2)*n); E=ricci(g,X)-2*n*sp.Matrix(len(X),len(X),lambda a,b:sp.diff(phi,X[a])*sp.diff(phi,X[b]))
    y=sp.symbols('y',positive=True); d2=sp.diff(f(y),y)/2; d3=sp.diff(d2,y); d4=sp.diff(d3,y)
    for y0,k0 in ((1.7,-0.9),(2.6,0.3),(1.2,-1.4)):
        F=f(sp.Float(y0,40)).subs(k,k0); v=sp.sqrt(F); s2=d2.subs({y:sp.Float(y0,40),k:k0}); s3=d3.subs({y:sp.Float(y0,40),k:k0})*v; s4=d4.subs({y:sp.Float(y0,40),k:k0})*F+d3.subs({y:sp.Float(y0,40),k:k0})*s2
        sub=[(sp.diff(Y,c,4),s4),(sp.diff(Y,c,3),s3),(sp.diff(Y,c,2),s2),(Yp,v if '--wrong' not in sys.argv else v*sp.Float(1.01,40)),(Y,sp.Float(y0,40)),(th,sp.Float(.37,40))]+[(a,sp.Float(.7+.2*i,40)) for i,a in enumerate(ang)]
        m=max(abs(complex(E[a,b].subs(sub).evalf(30))) for a in range(len(X)) for b in range(a,len(X))); worst=max(worst,m); print('n',n,'y',y0,'c',k0,'largest component of Ric - 2n dphi dphi: %.1e'%m)
print('PASS' if worst<1e-20 else 'FAIL')
