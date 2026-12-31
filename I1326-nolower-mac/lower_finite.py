"""lower_finite.py: the same at finite D, n = D - 2, from the leading exponents with both poles (center and light cone):
  N_j(L) = [r^2 - n + r sqrt(r^2 - 4 L) + sqrt(n (n - 4 L))] / (4 (1 - r^2/n)),  N_j(0) = r^2/(2 (1 - r^2/n));  the mode that belongs to the lower solution m sits where N_j(L) = N_m(0);
  growth = own growth of j + lam, L = lam (1 + sign lam/n).  n = infinity gives back lam = r_m (r_j - r_m)."""
import csv,os,cmath
from scipy.optimize import brentq
R='~/Source/choptuik-large-d/'; K=os.path.expanduser('~/Source/choptuik-coordinator-kit/gaps/no_echo_counts.csv'); d={}
for f in (R+'solver/newmath/no_echo_modes.csv',K):
    for q in csv.DictReader(open(f)):
        if q['D']!='inf': d.setdefault(float(q['D']),{})[int(q['j'])]=(float(q['r']),sorted(float(v) for v in q['real_rates'].split() if abs(float(v)-1)>1e-6))
for D in sorted(d):
    n=D-2; r={j:v[0] for j,v in d[D].items()}
    for j in sorted(d[D]):
        rr,m=d[D][j]; print(f'D {D:g} index {j} r {rr:.5f} Q {rr*rr/n:.4f}: rates',' '.join(f'{v:.4f}' for v in m), f'| lowest over 1 - Q: {m[0]/(1-rr*rr/n):.4f}' if m else '')
        N=lambda L:(rr*rr-n+rr*abs(rr*rr-4*L)**.5+(n*(n-4*L))**.5)/(4*(1-rr*rr/n)); top=rr*rr/4; own=rr*rr/2/(1-rr*rr/n)
        for i in range(j-1,0,-1):
            if i not in r: continue
            want=r[i]**2/2/(1-r[i]**2/n)
            if N(top)>want:
                N2=lambda L:(rr*rr-n-rr*(rr*rr-4*L)**.5+(n*(n-4*L))**.5)/(4*(1-rr*rr/n)); 
                if N2(0)>want or N2(top)<want: continue
                L=brentq(lambda x:N2(x)-want,0,top); br='second'
            else: L=brentq(lambda x:N(x)-want,0,top); br='first'
            lp=(-1+(1+4*L/n)**.5)/2*n; lm=(1-(1-4*L/n)**.5)/2*n; print(f'      lower {i} ({br} branch): L {L:.4f} -> growth {m[0]+L:.4f} plain, {m[0]+lp:.4f} with +, {m[0]+lm:.4f} with -')
