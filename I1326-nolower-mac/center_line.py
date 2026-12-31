"""center_line.py: at infinite D without an echo, is c^2 = 1 + 2 r^2 s (a straight line) as r grows?  And the leading level function with the true center, by quadrature on the real axis between the two turning points."""
import sys; sys.path.insert(0,'~/Source/choptuik-large-d/solver/newmath'); A=sys.argv; sys.argv=['x','--prec=400']
import no_echo_modes as M
from flint import arb
r_={}
import csv
for q in csv.DictReader(open('~/Source/choptuik-large-d/solver/newmath/no_echo_phase.csv')): r_[int(q['number'])-1]=q['r']
def center(r,K=60):
    """c^2 as a series in y = 2 r^2 s: list of floats"""
    rr=arb(r); ic,f,dk,kk,i2=M.back_inf(rr,K); c=[arb(1)]
    for k in range(K-1): c.append(sum((kk[i]*c[k-i] for i in range(k+1)),arb(0))/(k+1))
    C=[sum((c[i]*c[k-i] for i in range(k+1)),arb(0)) for k in range(K)]; s=1/(2*rr*rr); return [float(C[k]*s**k) for k in range(K)]
for j in (1,5,10,20,40):
    C=center(r_[j]); print(f'index {j:2d} r {float(r_[j]):.4f}: c^2 = 1 {C[1]:+.8f} y',' '.join(f'{C[k]:+.2e} y^{k}' for k in range(2,7)),'| at y = -0.5, 0.5: off the line by',f'{sum(C[k]*(-.5)**k for k in range(2,40)):+.2e} {sum(C[k]*.5**k for k in range(2,40)):+.2e}')
