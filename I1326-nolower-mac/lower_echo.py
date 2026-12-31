"""lower_echo.py: does each pair of growing modes of echoing solution k belong to a lower solution m = 1 ... k - 1?
(1) crude: the center as a straight line C = 1 + 2 L2 u; S_k from i w_k = S_k (R_k - S_k), R_k^2 = 2 L2_k; pair m: lam' = S_m (R_k - S_m), L = 2 + lam' - i w_k.  Nothing fitted.
(2) free: is L_km = 2 + z_m (y_k - z_m) - i w_k for some complex numbers z_m of the lower and y_k of the upper solution?  Fit to k <= 10, test on 11, 12, 15 (their y_k from own field: i w_k = z_k (y_k - z_k) needs z_k, so y_k is read from one pair)."""
import csv,cmath,math
import numpy as np
from scipy.optimize import least_squares
R='~/Source/choptuik-large-d/'; law={int(r['solution']):r for r in csv.DictReader(open(R+'solver/inner_conv/data/ladder_law_states.csv'))}; w={k:float(v['omega']) for k,v in law.items()}; L2={k:float(v['half_mean_F2']) for k,v in law.items()}; d={}
for r in csv.DictReader(open(R+'solver/newmath/mode_tones_table.csv')): d.setdefault(int(r['solution']),{})[int(r['dot'])]=complex(float(r['growth_solved'])-2,float(r['freq_solved']))        # lam' of the pair, dot 1 lowest
Sk={}
for k in w:
    a=math.sqrt(2*L2[k]); z=[(a+s*cmath.sqrt(a*a-4j*w[k]))/2 for s in (1,-1)]; Sk[k]=max(z,key=lambda v:v.real)
print('(1) crude line'); 
for k in (2,3,5,8,12):
    a=math.sqrt(2*L2[k]); print(k,'solved',' '.join(f'{2+v.real:.2f}{v.imag-w[k]:+.2f}i' for _,v in sorted(d[k].items())[:5])); print('  lower ',' '.join(f'{2+(Sk[m]*(a-Sk[m])).real:.2f}{(Sk[m]*(a-Sk[m])).imag-w[k]:+.2f}i' for m in range(k-1,max(0,k-6),-1)))
K=[k for k in sorted(d) if k<=12]; mx=11
def model(p,k,m,off): z=p[2*(m-1)]+1j*p[2*(m-1)+1]; y=p[2*mx+2*off]+1j*p[2*mx+2*off+1]; return z*(y-z)
def res(p):
    o=[]
    for i,k in enumerate(K):
        for j,v in d[k].items(): e=model(p,k,k-j,i)-v; o+=[e.real,e.imag]
    return np.array(o)
p0=[]
for m in range(1,mx+1): p0+=[Sk[m].real,Sk[m].imag]
for k in K: p0+=[math.sqrt(2*L2[k]),0]
s=least_squares(res,p0,max_nfev=4000,xtol=1e-14,ftol=1e-14); n=len(res(s.x)); print('(2) free numbers',len(p0),'data',n,'rms',round(float(np.sqrt((s.fun**2).mean())),4),'worst',round(float(np.abs(s.fun).max()),4)); 
for m in (1,2,3,5,8,11): print('   z',m,np.round(s.x[2*m-2:2*m],4),' crude S',np.round([Sk[m].real,Sk[m].imag],4))
print('   y',' '.join(f'{k}:{s.x[2*mx+2*i]:.3f}{s.x[2*mx+2*i+1]:+.3f}i' for i,k in enumerate(K)))
