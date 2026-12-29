from ev import *
from scipy.interpolate import CubicSpline
# for each k, spline of log Delta vs log n; evaluate at given z=k n^-1.5 (then n = (k/z)^(2/3))
by=collections.defaultdict(list)
for q,Dv,dv in BALL: by[int(q)].append((Dv,dv))
sp={}
for q,a in by.items():
    a=np.array(sorted(set(a)));
    if len(a)>5: sp[q]=(CubicSpline(np.log(a[:,0]-2),np.log(a[:,1])),a[0,0]-2,a[-1,0]-2)
print("z=k n^-1.5 ; (Delta-Dinf) for k")
ks=[2,3,4,5,6,7,8,9,10,11]
print("z     "+"".join(f"{q:9d}" for q in ks))
for z in (0.02,0.05,0.1,0.2,0.3,0.5,0.8,1.2,2,3,5):
    out=[]
    for q in ks:
        n=(q/z)**(2/3.)
        s,a0,a1=sp[q]
        out.append(f"{math.exp(s(math.log(n)))-ST[q]:9.4f}" if a0<=n<=a1 else "       --")
    print(f"{z:5} "+"".join(out))
print("\nlocal exponent of F=Delta-Dinf in z, and F")
zs=[1e-4,3e-4,1e-3,3e-3,0.01,0.02,0.05,0.1,0.2]
for q in (3,5,8,11,20,30,50):
    if q not in sp: continue
    s,a0,a1=sp[q]; out=[]
    for z in zs:
        n=(q/z)**(2/3.)
        out.append(math.exp(s(math.log(n)))-ST[q] if a0<=n<=a1 else None)
    print(q," ".join("      --" if f is None else f"{f:8.4f}" for f in out))
    print("  exp"," ".join("      --" if (f is None or g is None) else f"{math.log(g/f)/math.log(zs[i+1]/zs[i]):8.3f}" for i,(f,g) in enumerate(zip(out,out[1:]))))
