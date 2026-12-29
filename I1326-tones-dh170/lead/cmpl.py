import sys,csv,numpy as np
k=int(sys.argv[1])
z=[(float(r['lam_re']),float(r['lam_im'])) for r in csv.DictReader(open(f'lead_{k}.csv'))]
z=np.array([(a+2,b) for a,b in z if b>1e-6 and a>-0.5])
front,dots=z[0],z[1:]
print('front',front,'ntones above front',len(dots))
d=np.diff(dots,axis=0)
print('mean step dots 2..:',d[1:].mean(axis=0))
print('steps per rung g:',np.round(d[:,0],4))
try:
    S=[r for r in csv.DictReader(open('~/Source/out-tones/tab/steps.csv')) if int(r['solution'])==k]
    for q,c in (('g','dg'),('f','df')):
        for kind in ('solved','corrected','averaged'):
            print(c,kind,np.mean([float(r[f'{c}_{kind}']) for r in S[1:]]))
except Exception as e: print(e)
