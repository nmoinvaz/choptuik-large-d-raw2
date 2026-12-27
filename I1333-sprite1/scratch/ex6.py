import sys,time
sys.path.insert(0,'~/wwinding/solver/newmath')
sys.argv=['x','--prec=400']
import no_echo_modes as nm, no_echo as ne
from flint import arb
D=12;n=D-2;K=100
r=nm.strength(n,1,K); B=nm.back(n,r,K); f=lambda l: nm.mode(B,l,K)
for (x0,x1,y1) in ((-0.487,6,8),(-3,6,8),(-6,6,12)):
    t=time.time(); w,big=nm.winding(f,x0,x1,y1); print(x0,x1,y1,"winding %.4f big %.2f time %.0f"%(w,big,time.time()-t),flush=True)
