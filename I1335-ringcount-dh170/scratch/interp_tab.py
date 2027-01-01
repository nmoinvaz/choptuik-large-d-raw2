import sys, numpy as np
from scipy.interpolate import make_interp_spline
def load(p):
    z=np.load(p); h=float(z["h"]); s=z["s"]
    ext=np.r_[s-h,s,s+h]
    tile=lambda a: np.tile(a,(3,1) if a.ndim==2 else 3)
    Y=np.c_[tile(z["cG"]),tile(z["cb"]),tile(z["g1"])]
    spl=make_interp_spline(ext,Y,k=5,axis=0)
    fine=np.linspace(0,h,200001)
    g=spl(fine)[:,-1]
    # parabola through the max
    i=int(np.argmax(g)); pk=fine[i]
    return dict(z=z,h=h,spl=spl,pk=pk,D=float(z["D"]),nc=z["cG"].shape[1])
def build(srcs, Dt, ref, N=2000, out=None):
    """srcs: list of paths, ref: index into srcs whose origin is kept"""
    S=[load(p) for p in srcs]
    Ds=np.array([t["D"] for t in S])
    # lagrange weights
    w=[]
    for j in range(len(S)):
        v=1.0
        for k in range(len(S)):
            if k!=j: v*=(Dt-Ds[k])/(Ds[j]-Ds[k])
        w.append(v)
    ht=sum(wj*t["h"] for wj,t in zip(w,S))
    ref_u=S[ref]["pk"]/S[ref]["h"]
    u=np.arange(N)/N
    nc=S[0]["nc"]
    acc=0
    for wj,t in zip(w,S):
        s=((u-ref_u+t["pk"]/t["h"])%1.0)*t["h"]
        v=t["spl"](s)
        v[:,-1]=np.log(v[:,-1])
        acc=acc+wj*v
    acc[:,-1]=np.exp(acc[:,-1])
    z0=S[ref]["z"]
    np.savez(out, D=Dt, h=ht, S=int(z0["S"]), s=u*ht, g1=acc[:,-1], cG=acc[:,:nc], cb=acc[:,nc:2*nc], xs=z0["xs"], x1=z0["x1"], w0=z0["w0"])
    return w
if __name__=="__main__":
    a=sys.argv
    out=a[1]; Dt=float(a[2]); ref=int(a[3]); srcs=a[4:]
    print(build(srcs,Dt,ref,out=out))
