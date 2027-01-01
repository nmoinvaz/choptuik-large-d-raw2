import sys, csv, numpy as np
sys.path.insert(0,"../proof"); import la
def rd(f):
    r=[v for v in csv.DictReader(open(f))]
    return (np.array([float(v["number"]) for v in r]), np.array([complex(float(v["g_re"]),float(v["g_im"])) for v in r]),
            np.array([float(v["omega"]) for v in r]), np.array([float(v["A"]) for v in r]))
def fit(n,g,env,turns=(-1,0,1),deg=2):
    X=np.array([env*(n-3.75)**p*np.exp(2j*np.pi*h*n) for h in turns for p in range(deg+1)]).T
    D=np.block([[X.real,-X.imag],[X.imag,X.real]])
    s=la.lstsq(D,np.concatenate([g.real,g.imag]),cov=False).x
    co=(s[:X.shape[1]]+1j*s[X.shape[1]:]).reshape(len(turns),deg+1)
    res=X@co.ravel()-g
    return co, np.sqrt(np.mean(abs(res)**2)/np.mean(abs(g)**2)), np.sqrt(np.mean(abs(res/g)**2))
def rat(co,v): 
    a=lambda c:abs(sum(c[p]*(v-3.75)**p for p in range(3)))
    return a(co[2])/a(co[0])
n,g,w,A=rd("data/miss_line_J44.csv")
for name,env in [("none",np.ones_like(n)),("1/|g| smooth: exp(p2)",None),("e^{-pi w}",np.exp(-np.pi*w)),("e^{pi w}",np.exp(np.pi*w))]:
    if env is None:
        c=np.polyfit(n,np.log(abs(g)),1); env=np.exp(np.polyval(c,n)); name="exp(%.3f n)"%c[0]
    co,l1,l2=fit(n,g,env)
    print(name,"rms left %.3f rel left %.3f"%(l1,l2),["%.3f"%rat(co,v) for v in (2,3,4,5)])
    co,l1,l2=fit(n,g/env,np.ones_like(n)); print("   g/env: rms left %.3f"%l1,["%.3f"%rat(co,v) for v in (2,3,4,5)])
for k in np.arange(2.0,3.6,0.2):
    co,l1,l2=fit(n,g*np.exp(k*n),np.ones_like(n)); print("kappa %.1f rms left %.4f"%(k,l1),["%.3f"%rat(co,v) for v in (2,3,4,5)])
print("--- envelopes from ln|g|")
for d in (1,2,3):
    c=np.polyfit(n,np.log(abs(g)),d)
    for name,env in (("exp deg %d"%d,np.exp(np.polyval(c,n))),):
        co,l1,_=fit(n,g/env,np.ones_like(n)); r=[1/x for x in (rat(co,v) for v in (2,2.5,3,3.5,4,4.5,5,5.5))]
        print(name,np.round(c,3),"left %.4f"%l1,np.round(r,3))
for ln in (-1.2,0.0,1.2):
    m=[v for v in csv.DictReader(open("data/miss_map.csv")) if abs(float(v["ln_size"])-ln)<1e-6 and 2-1e-6<=float(v["number"])<=5.5+1e-6]
    nn=np.array([float(v["number"]) for v in m]); gg=np.array([complex(float(v["g_re"]),float(v["g_im"])) for v in m])
    for d in (1,2):
        c=np.polyfit(nn,np.log(abs(gg)),d); co,l1,_=fit(nn,gg/np.exp(np.polyval(c,nn)),np.ones_like(nn)); print("map ln_size",ln,d,"left %.4f"%l1,np.round([1/rat(co,v) for v in (2,3,4,5)],3))
