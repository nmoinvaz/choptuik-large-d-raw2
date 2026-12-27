import sys,math
sys.path.insert(0,'~/wwinding/solver/newmath')
D=float(sys.argv[1]);j=int(sys.argv[2]);K=int(sys.argv[3])
sys.argv=['x','--prec=400']
import no_echo_modes as nm, no_echo as ne
from flint import arb
n=D-2
r=nm.strength(n,j,K); c,E,O=ne.center(n,r,K); cf=[float(v) for v in c]
Q=float(r)**2/n; N=n/(2*(1-Q))
cx=lambda x: sum(v*x**(2*i) for i,v in enumerate(cf[:60]))
a,b=0.3,2.0
for _ in range(60):
    m=(a+b)/2
    if cx(m)>m: a=m
    else: b=m
uc=a*a
lg=lambda v: math.log(abs(v)) if v!=0 else -1e9
env=lambda k: max(lg(cf[i]) for i in range(k-4,k+4))
s1=(env(K-8)-env(K//2))/(K-8-K//2)
print(f"D {D} j {j} r {float(r):.8f} Q {Q:.4f} N {N:.4f} x_c {a:.6f} u_c {uc:.5f} 1/u_2 {math.exp(s1):.5f} u_2/u_c {math.exp(-s1)/uc:.3f}")
