import sys,time
sys.path.insert(0,'~/wwinding/solver/newmath')
sys.argv=['x','--prec=400']
import no_echo_modes as nm, no_echo as ne
from flint import ctx
for prec in (400,900):
    ctx.prec=prec
    r=nm.strength(10,1,100); B=nm.back(10,r,100); f=lambda l: nm.mode(B,l,100)
    zs=nm.real_modes(f,-38.0,-33.0,0.1); print(prec,["%.7f"%z for z in zs],flush=True)
