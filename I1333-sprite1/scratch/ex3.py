import sys
sys.path.insert(0,'~/wwinding/solver/newmath')
sys.argv=['x','--prec=600']
import no_echo_modes as nm, no_echo as ne
from flint import arb
D=12;n=D-2;K=120
r=nm.strength(n,1,K); B=nm.back(n,r,K)
_,c,E,O,q,cw=B
Q=float(r)**2/n; N=n/(2*(1-Q)); print("Q",Q,"N",N)
# modified mode returning all o
def modeall(B,lam,K):
    n,c,E,O,q,cw=B; cv=nm.cv
    e,o,d,g,b=[lam*0],[lam*0+1],[lam*0],[lam*0],[lam*0]; G=[2*k*v for k,v in enumerate(c)]; h=[(2*k+n-1)*v for k,v in enumerate(E)]; O2=[2*k*v for k,v in enumerate(O)]
    for k in range(1,K):
        he=[(2*i+n-1)*v for i,v in enumerate(e)]; s=(2*k-1+lam)*o[k-1]-cv(he,c,k,0,k-1)-cv(d,h,k,0,k-1)-cv(e,G,k,0,k-1)-cv(g,E,k,0,k-1)
        e.append(s/(2*k+n-1)); b.append(-(4*cv(e,E,k)+4*cv(o,O,k-1)+cv(b,q,k,0,k-1))/(2*k+n-1))
        g.append(cv(d,q,k,0,k-1)-cv(b,cw,k)); d.append(g[k]/(2*k))
        o.append(((2*k+lam)*e[k]-cv([2*i*v for i,v in enumerate(o)],c,k,0,k-1)-cv(d,O2,k)-cv(o,G,k,0,k-1)-cv(g,O,k))/(2*k))
    return o
import math
for lam in (0.5,0.0,-0.3,-0.6,-1.0,-1.5,-2.0,-3.0,-4.5):
    o=modeall(B,arb(lam),K); 
    rat=[float(o[k]/o[k-1]) for k in (60,100,119)]
    # radius estimate and exponent
    print(lam, "nu_pred %.3f"%(N-1-lam/(1-Q)), "ratios", ["%.5f"%v for v in rat], "log10|o_K| %.2f"%math.log10(abs(float(o[-1]))))
