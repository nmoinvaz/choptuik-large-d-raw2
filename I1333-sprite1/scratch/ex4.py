import sys
sys.path.insert(0,'~/wwinding/solver/newmath')
sys.argv=['x','--prec=600']
import no_echo_modes as nm, no_echo as ne
from flint import arb
D=12;n=D-2
rs={}
for K in (60,90,120):
    rs[K]=nm.strength(n,1,K)
for K in (60,90):
    print(K,"r_K - r_120 = %.3e"%float(rs[K]-rs[120]))
for K in (90,120):
    B=nm.back(n,rs[K],K); f=lambda l: nm.mode(B,l,K)
    zs=nm.real_modes(f,-6,0.0,0.05); print(K,[ "%.10f"%z for z in zs])
