"""identity: along an ingoing ray with tau=-ln r, mu=2m/r^(n-1) and g=sqrt2 dphi/dln r obey dln(1-mu)/dtau = ... ; check W=int (1-n mu)/(1-mu) dtau by symbols"""
import sympy as sp
n,mu,g=sp.symbols('n mu g')
# Bondi: gb=(1-mu)G ; G=exp(int 2 r phi_r^2) ; on an ingoing ray dr/du=-gb/2.  Outgoing derivative along u=const is not what is needed; use the double-null mass equation:
# for ds^2=g2+r^2dOm, D_a D_b r + ... => along the ingoing null vector k (r as parameter, k^r=-1 in tau: k=d/dtau), mass function mu: 1-mu=|dr|^2
# d mu/d tau for R_ab=2n phi_a phi_b : r d(mu)/dr|_ray = -(n-1)mu + (1-mu) g^2 *c ; fix c from the exact reversal
t,s=sp.symbols('t s'); M=1-(n-1)*(n+1-t**2)/n**2; dtau_dchi=-(t+s)/n
dM=sp.diff(M,t)*(1-t**2)/dtau_dchi; G=-(1+s*t)/(s+t); c=sp.symbols('c')
expr=dM-( (n-1)*M-(1-M)*c*G**2 ); print('c from the exact reversal:',sp.simplify(sp.solve(expr,c)[0].subs(n,s**2-1)))
