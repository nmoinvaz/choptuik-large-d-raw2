"""exact algebra: (E1) from (7), (E2), the formal solution, R_K, G_l, with q symbolic"""
import sympy as sp
w,ps,ka,n,q,z,lam,f,fp=sp.symbols('w psi kappa n q z lambda f fp')
# (7): (w(w+2)+k(w+psi)^2) psi' = 2N((1+w)psi-w), N=n(1+kappa)/2 ; 1+f=(1+w)(1-psi); zeta=1/(1-(1+w)^2/k^2), k^2=kappa/(1+kappa)
N=n*(1+ka)/2; k2=ka/(1+ka); ze=1/(1-(1+w)**2/k2); psi=1-(1+f)/(1+w)
psip=2*N*((1+w)*psi-w)/(w*(w+2)+ka*(w+psi)**2)
F=sp.Function('F'); # f as function of w: 1+f=(1+w)(1-psi) -> f_w=(1-psi)-(1+w)psi'
f_w=(1-psi)-(1+w)*psip; f_ze=sp.together(f_w/sp.diff(ze,w))
Q=1/(1+ka); Z=ze-1; C=1+Q*Z; L_=n*k2
W=C*(1+2*ze*f)+ze**2*f**2
print('(E1) from (7):',sp.simplify(sp.together(W*(2*ze*Z*f_ze-1-f)-L_*Z**2*f)))
# formal solution
zeta=1+z; c=1+q*z
def Wf(x): return c*(1+2*zeta*x)+zeta**2*x**2
Kmax=4; fl={}
for m in range(0,Kmax):
    s=sum(lam**(-l)*fl[l] for l in fl); e=sp.expand(Wf(s)*(2*zeta*z*sp.diff(s,z)-1-s)) if fl else sp.expand(c*(-1))
    fl[m+1]=sp.expand(e.coeff(lam,-m)/z**2) if m else sp.expand(-c/z**2)
P={l:sp.expand(fl[l]*z**(2*l)) for l in fl}
for l in P:
    pq=sp.Poly(P[l],z); print('l',l,'P_l polynomial in z deg',pq.degree(),'| divisible by c:',sp.simplify(P[l].subs(z,-1/q))==0,'| q-degree of z^i coeff <= i:',all(sp.degree(pq.coeff_monomial(z**i),q)<=i for i in range(pq.degree()+1) if pq.coeff_monomial(z**i)!=0),'| f_l*zeta bounded at infinity:',pq.degree()<=2*l-1)
for K in (1,2,3,4):
    s=sum(lam**(-l)*fl[l] for l in range(1,K+1)); R=sp.expand(Wf(s)*(2*zeta*z*sp.diff(s,z)-1-s)-lam*z**2*s)
    co={m:sp.expand(R.coeff(lam,-m)) for m in range(-1,3*K+2)}; nz=[m for m in co if co[m]!=0]
    ok=all(sp.Poly(sp.expand(co[m]*z**(2*m)),z) is not None and sp.simplify(co[m].subs(z,-1/q))==0 for m in nz)
    print('K',K,'orders of 1/lambda left in R_K:',nz,'each = c*Q_l*z^-2l:',ok)
# rate mu
mu=lambda x: sp.Rational(1,2)*(1/z-1/zeta)+lam*z*(c-zeta**2*x**2)/(2*zeta*Wf(x)**2)
x=sp.symbols('x'); rhs=(1+x)/(2*zeta*z)+lam*z*x/(2*zeta*Wf(x)); print('(E2):',sp.simplify(sp.diff(rhs,x)-mu(x)))
# G_l: expand in t=1/lambda
t=sp.symbols('t'); s=sum(t**l*fl[l] for l in fl); ser=sp.series(sp.together((c-zeta**2*s**2)*c/Wf(s)**2),t,0,Kmax+1).removeO()
G={}
for l in range(1,Kmax+1):
    G[l]=sp.expand(sp.cancel(ser.coeff(t,l)*z/(2*zeta*c)*z**(2*l-1))) # lambda^(1-l) G_l z^(1-2l)
    p=sp.Poly(G[l],z); print('G',l,'degree',p.degree(),'(<=',2*l-2,') q-degrees ok',all(sp.degree(p.coeff_monomial(z**i),q)<=i for i in range(p.degree()+1) if p.coeff_monomial(z**i)!=0),'rho_l =',sp.factor(p.coeff_monomial(z**(2*l-2))))
E_=1+(1/(2*q*t)+sp.sqrt(1/(4*q**2*t**2)+2/(q*t)))/2
print('E-L series:',sp.series(sp.simplify(1+(sp.sqrt(1+8*q*t)-1)/(4*q*t)),t,0,Kmax))
import pickle; pickle.dump({'P':{l:str(P[l]) for l in P},'G':{l:str(G[l]) for l in G}},open(__file__.replace('alg.py','pg.pkl'),'wb'))
