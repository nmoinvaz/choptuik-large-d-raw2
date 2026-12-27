import sys,time
sys.path.insert(0,'~/wwinding/solver/newmath')
sys.argv=['x','--prec=600']
import no_echo_modes as nm, no_echo as ne
from flint import arb,acb
D=12;n=D-2;j=1
for K in (120,150):
    t=time.time(); r=nm.strength(n,j,K); B=nm.back(n,r,K); print(K,float(r),time.time()-t)
    f=lambda l: nm.mode(B,l,K)
    t=time.time(); zs=nm.real_modes(f,-6,0.0,0.05); print(' real zeros in (-6,0):',[round(z,6) for z in zs],time.time()-t)
