from ev2 import *
S=Set(4)
for q in (1,2,3,4,5,6,8,11):
    m=S.kk==q; n=S.n[m]; t=np.log(S.d[m]/S.d8[m])
    out=[]
    for name,var in (("1/(1+n/2)",1/(1+n/2)),("1/(1+n/6)",1/(1+n/6)),("lnn",np.log(n)),("n^-.5",n**-.5)):
        z=2*(var-var.min())/(var.max()-var.min())-1
        res=[]
        for deg in range(2,14):
            P=np.array([ch(z,[0]*j+[1]) for j in range(deg+1)]).T
            co=np.linalg.lstsq(P,t,rcond=1e-13)[0]; res.append((100*abs(P@co-t).max(),deg+1))
        d1=[nn for e,nn in res if e<=0.01]
        out.append(f"{name}: {d1[0] if d1 else '>14'}")
    print(q,m.sum(),n.min(),n.max()," ".join(out))
