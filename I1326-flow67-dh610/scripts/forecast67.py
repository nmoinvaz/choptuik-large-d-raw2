import csv,sys,numpy as np
from scipy.interpolate import CubicSpline
r=list(csv.DictReader(open('/home/nathan/Worktrees/choptuik-large-d/flow67/hp/data/solutions_all_D.csv')))
S={}
for k in range(3,8):
    rows=sorted({float(x['D']):float(x['Delta']) for x in r if x['solution']==str(k) and x['best']=='1' and float(x['D'])<1e6}.items())
    S[k]=np.array(rows)
f={k:CubicSpline(np.log(S[k][:,0]-2),S[k][:,1],extrapolate=False) for k in S}
def fc(D,a,b,c):
    x=np.log(D-2); d=[f[q](x) for q in (a,b,c)]
    return d[2]+2*(d[2]-d[1])-(d[1]-d[0]), d
print('solution 6 = s5 + 2(s5-s4) - (s4-s3), splines in ln(D-2); bias = forecast - CSV at the stored D 7.4-8.5')
for D in (8.5,8.25,8.0,7.8,7.6,7.4):
    x,d=fc(D,3,4,5); kn=dict(S[6]).get(D); print('s6 D %.2f forecast %.4f known %s'%(D,x,'%.4f'%kn if kn else '-'))
print('forecast below the stored range (bias +0.0016 at 7.4 and growing toward lower D):')
for D in (7.2,7.0,6.8,6.6,6.4,6.2,6.0):
    x,d=fc(D,3,4,5); print('s6 D %.2f forecast %.4f  steps s4-s3 %.4f s5-s4 %.4f'%(D,x,d[1]-d[0],d[2]-d[1]))
print('solution 7 = s6 + 2(s6-s5) - (s5-s4)')
for D in (9.3,9.0,8.8,8.6,8.4,8.2,8.0,7.8,7.6,7.4):
    x,d=fc(D,4,5,6); kn=dict(S[7]).get(D); print('s7 D %.2f forecast %.4f known %s'%(D,x,'%.4f'%kn if kn else '-'))
