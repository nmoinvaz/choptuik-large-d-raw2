import sys,math
sys.path.insert(0,'~/wwinding/solver/newmath')
sys.argv=['x','--prec=500']
import no_echo_modes as nm, no_echo as ne
from flint import arb
exec(open('ex3.py').read().split("import math")[0].split("D=12")[0])  # imports only
D=12;n=D-2;K=125;j=1
r=nm.strength(n,j,K); B=nm.back(n,r,K); _,c,E,O,q,cw=B
Q=float(r)**2/n; N=n/(2*(1-Q))
# u_c: solve c(x)=x
cf=[float(v) for v in c[:60]]
def cx(x): return sum(v*x**(2*i) for i,v in enumerate(cf))
a,b=0.5,1.6
for _ in range(60):
    m=(a+b)/2
    if cx(m)>m: a=m
    else: b=m
uc=a*a; print("Q",Q,"N",N,"x_c",a,"u_c",uc)
# modeall as in ex3
def modeall(lam):
    n,c,E,O,q,cw=B; cv=nm.cv
    e,o,d,g,b=[lam*0],[lam*0+1],[lam*0],[lam*0],[lam*0]; G=[2*k*v for k,v in enumerate(c)]; h=[(2*k+n-1)*v for k,v in enumerate(E)]; O2=[2*k*v for k,v in enumerate(O)]
    for k in range(1,K):
        he=[(2*i+n-1)*v for i,v in enumerate(e)]; s=(2*k-1+lam)*o[k-1]-cv(he,c,k,0,k-1)-cv(d,h,k,0,k-1)-cv(e,G,k,0,k-1)-cv(g,E,k,0,k-1)
        e.append(s/(2*k+n-1)); b.append(-(4*cv(e,E,k)+4*cv(o,O,k-1)+cv(b,q,k,0,k-1))/(2*k+n-1))
        g.append(cv(d,q,k,0,k-1)-cv(b,cw,k)); d.append(g[k]/(2*k))
        o.append(((2*k+lam)*e[k]-cv([2*i*v for i,v in enumerate(o)],c,k,0,k-1)-cv(d,O2,k)-cv(o,G,k,0,k-1)-cv(g,O,k))/(2*k))
    return o
ol=modeall(arb(1))
lg=lambda v: math.log(abs(float(v))) if abs(float(v))>0 else -1e9
print("at lam=1, log|o_k|:",[round(lg(ol[k]),2) for k in (40,60,80,100,120)])
# slope of log|o_k| between windows (max over 8 consecutive)
def env(o,k): return max(lg(o[i]) for i in range(k-4,k+4))
s1=(env(ol,120)-env(ol,80))/40; print("analytic tail: 1/u_2 =",math.exp(s1),"u_2 =",math.exp(-s1), "u2/uc",math.exp(-s1)/uc)
o0=modeall(arb(0))
# singular tail amplitude at lam=0: |o_K| K^(nu+1) uc^K
nu0=N-1; A0=lg(o0[K-1])+(nu0+1)*math.log(K-1)+(K-1)*math.log(uc); print("A0 (log)",A0)
B0=env(ol,120)-0  # log size of analytic tail at K≈120
for Kt in (100,125):
    # solve  lgA + -(nu+1) ln K - K ln uc = env_ol(K)   with nu = N-1-lam/(1-Q)
    # analytic tail at Kt: extrapolate env
    tail=env(ol,120)+s1*(Kt-120)
    lam_lim=None
    for lam in [-0.1*i for i in range(0,600)]:
        nu=N-1-lam/(1-Q); sing=A0-(nu+1)*math.log(Kt)+(nu0+1)*math.log(Kt)  - Kt*math.log(uc)*0 - 0
        # amplitude scaled: |o_K|(lam) ≈ exp(A0)*Kt^-(nu+1)*uc^-Kt
        sing=A0-(nu+1)*math.log(Kt)-Kt*math.log(uc)
        if sing<tail: lam_lim=lam;break
    print("K",Kt,"predicted lam_lim",lam_lim)
