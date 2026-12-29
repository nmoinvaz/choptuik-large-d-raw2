import csv,numpy as np
R=list(csv.DictReader(open('steps.csv')))
print('sol rungs | slope of growth step per rung (x1e-3): solved corrected averaged | slope of freq step (x1e-3)')
for k in (6,7,8,9,10,11,12,15):
    r=[x for x in R if int(x['solution'])==k]; n=len(r)
    idx=np.arange(n); sel=idx>=2
    out=[]
    for q in ('dg','df'):
        for kind in ('solved','corrected','averaged'):
            y=np.array([float(x[f'{q}_{kind}']) for x in r])
            out.append(np.polyfit(idx[sel],y[sel],1)[0]*1e3)
    print(k,n,' | %6.2f %6.2f %6.2f | %6.2f %6.2f %6.2f'%tuple(out))
