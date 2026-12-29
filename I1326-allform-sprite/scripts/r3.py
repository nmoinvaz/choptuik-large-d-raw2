from ev import *
# q = (Delta-Dinf) n / k^(2/3) against y = k^(2/3)/n, rows only
for q in (3,4,5,6,8,11,15,20,30,40,50):
    s=BALL[BALL[:,0]==q]; n=s[:,1]-2
    F=(s[:,2]-ST[q]); y=q**(2/3)/n; Q=F/y
    sel=np.argsort(y)
    pick=[i for i in sel if y[i]<0.2][:]
    # print up to 5 smallest-y rows
    print(q," ".join(f"y={y[i]:.4f}:q={Q[i]:.3f}" for i in pick[:3]), "| ymax rows:"," ".join(f"{y[i]:.3f}:{Q[i]:.2f}" for i in pick[-2:]))
