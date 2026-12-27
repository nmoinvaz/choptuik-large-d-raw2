import sys,math
sys.path.insert(0,'~/wwinding/solver/newmath')
sys.argv=['x','--prec=600']
import no_echo_modes as nm, no_echo as ne
from flint import arb
D=12;n=D-2;K=150
r=nm.strength(n,1,K); c,E,O=ne.center(n,r,K)
for name,s in (("c",c),("E",E),("O",O)):
    print(name,["%.5f"%float(s[k]/s[k-1]) for k in (50,80,110,140,149)], "log10|last| %.1f"%math.log10(abs(float(s[-1]))))
# mean ratio sign pattern: complex singularity? check oscillation
print([ "%.2e"%float(c[k]) for k in range(140,150)])
