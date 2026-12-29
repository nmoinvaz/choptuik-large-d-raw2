import csv,collections,numpy as np,math
from scipy.interpolate import CubicSpline
rs=list(csv.DictReader(open("solver/newmath/cone_law_J.csv")))
by=collections.defaultdict(list)
for r in rs: by[int(r["solution"])].append(r)
sp={}
for k in (1,2,3,4):
    a=sorted([r for r in by[k] if r["D"] not in ("inf","")],key=lambda r:float(r["D"]))
    D=np.array([float(r["D"]) for r in a]); 
    sp[k]={q:(CubicSpline(D,np.array([float(r[q]) for r in a])),D[0],D[-1]) for q in ("Delta","omega","x","J","J_minus_2k")}
    print(k,len(a),D[0],D[-1])
print("D  | J1 J2 J3 | dJ21 dJ32 | x1 x2 x3 | dx21 dx32 | J-2k: 1 2 3 | omega steps | Delta steps")
for D in (3.2,3.5,4,4.5,5,6,7,8,10):
    def g(k,q):
        s,a,b=sp[k][q]; return float(s(D)) if a<=D<=b else float("nan")
    J=[g(k,"J") for k in (1,2,3)];X=[g(k,"x") for k in (1,2,3)];W=[g(k,"omega") for k in (1,2,3)];De=[g(k,"Delta") for k in (1,2,3)];JM=[g(k,"J_minus_2k") for k in (1,2,3)]
    print(f"{D:4} J {J[0]:.3f} {J[1]:.3f} {J[2]:.3f} | {J[1]-J[0]:.3f} {J[2]-J[1]:.3f} | x {X[0]:.4f} {X[1]:.4f} {X[2]:.4f} | {X[1]-X[0]:.4f} {X[2]-X[1]:.4f} | J-2k {JM[0]:.3f} {JM[1]:.3f} {JM[2]:.3f} | w {W[1]-W[0]:.3f} {W[2]-W[1]:.3f} | De {De[1]-De[0]:.3f} {De[2]-De[1]:.3f}")
