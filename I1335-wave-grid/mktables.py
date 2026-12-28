import csv,sys,glob,collections
R='~/outwavelow/I1335-wave-grid/'
rows=[]
for f in sorted(glob.glob(R+'cl12_D*.csv')): rows+= [dict(r,src='M12') for r in csv.DictReader(open(f))]
rows16=[]
for f in sorted(glob.glob(R+'cl16_D*.csv')): rows16+= [dict(r,src='M16') for r in csv.DictReader(open(f))]
key=lambda r:(r['type'],float(r['D']),int(r['l']))
cases=sorted({key(r) for r in rows}, key=lambda k:(k[0],-k[1],k[2]))
for k in cases:
    rr=[r for r in rows if key(r)==k]; r16=[r for r in rows16 if key(r)==k]
    print(f"{k[0]} D {k[1]} l {k[2]}")
    for r in rr[:4]:
        z=complex(float(r['lambda_re']),float(r['lambda_im']))
        m=[x for x in r16 if abs(complex(float(x['lambda_re']),float(x['lambda_im']))-z)<0.06]
        s16=(f"M16: {float(m[0]['lambda_re']):+.4f} {float(m[0]['lambda_im']):+.3f}i in {m[0]['grids']}/{m[0]['of']}" if m else "M16: none")
        print(f"   {z.real:+.4f} {z.imag:+.3f}i in {r['grids']}/{r['of']} range Re {float(r['spread_re']):.1e} IQR Re {float(r['iqr_re']):.1e}  {s16}")
