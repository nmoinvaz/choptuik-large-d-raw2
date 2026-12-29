from ev import *
from scipy.interpolate import CubicSpline
by=collections.defaultdict(list)
for q,Dv,dv in BALL: by[int(q)].append((Dv,dv))
sp={}
for q,a in by.items():
    a=np.array(sorted(set(a)))
    if len(a)>5: sp[q]=(CubicSpline(np.log(a[:,0]-2),np.log(a[:,1])),a[0,0],a[-1,0])
def val(q,D):
    s,a,b=sp[q]; return math.exp(float(s(math.log(D-2)))) if a<=D<=b else None
print("D     e_k=(D_k-(2D_{k+1}-D_{k+2}))/(D_{k+2}-D_{k+1}) for k=1..6")
for D in (5.5,6,7,8,10,12,15,20,30,60):
    out=[]
    for k in range(1,7):
        v=[val(k+i,D) for i in range(3)]
        out.append("   --  " if None in v else f"{(v[0]-(2*v[1]-v[2]))/(v[2]-v[1]):+.4f}")
    print(f"{D:5} "+" ".join(out))
