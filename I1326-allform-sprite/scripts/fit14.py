import csv, math, sys, itertools, numpy as np
R="~/wallform/"
W={int(r["solution"]):2*math.pi/float(r["Delta"]) for r in csv.DictReader(open(R+"solver/inner_conv/data/ladder_law_states.csv"))}
A=np.load("~/outallform/start/low14.npy")
# thin solution 1..11 to at most 60 rows evenly in ln(D-2)
def thin(B,n=60):
    out=[]
    for k in sorted(set(B[:,0])):
        s=B[B[:,0]==k]; s=s[np.argsort(s[:,1])]; t=np.log(s[:,1]-2); g=np.linspace(t[0],t[-1],n); out.append(s[sorted({int(np.argmin(abs(t-a))) for a in g})])
    return np.vstack(out)
def run(kmin,xvar,vvar,base,I,J,Dmin,c=0.35,stair=1.0,verbose=0,xmax=None):
    B=A[(A[:,0]>=kmin)&(A[:,1]>=Dmin)]
    x0=B[:,0]/(B[:,1]-2)
    if xmax: B=B[x0<=xmax]
    B=thin(B); k,D,d,lw=B.T; w=np.array([W[int(q)] for q in k]); n=D-2
    X={"x":k/n,"y":w**2/1.89506/n,"n":1/n}[xvar]; cc={"x":c,"y":c*4,"n":c}[xvar]; u=X/(X+cc)
    v={"rk":k**-.5,"w":3.8221/w,"k":1/k}[vvar]
    t=np.log(lw/d) if base=="law" else np.log(d*w/(2*math.pi))
    tm=[(i,j) for j in range(J+1) for i in range(1,int(I-stair*j+1e-9)+1)]
    um,vm=u.max(),v.max(); vl=v.min()
    P=np.array([ (u/um)*np.polynomial.chebyshev.chebval(2*u/um-1,[0]*(i-1)+[1])*np.polynomial.chebyshev.chebval(2*(v-vl)/(vm-vl)-1,[0]*j+[1]) for i,j in tm]).T
    fitres=lambda m: np.linalg.lstsq(P[m],t[m],rcond=1e-13)[0]
    allm=np.ones(len(k),bool); r=100*(P@fitres(allm)-t); ins={int(q):abs(r[k==q]).max() for q in set(k)}
    loo={}
    for q in (1,2,3,4,5,8,11):
        if q<kmin: continue
        m=k!=q; e=100*(P[~m]@fitres(m)-t[~m]); loo[q]=abs(e).max()
    return len(tm),max(ins.values()),loo
if __name__=="__main__":
    print("all solutions 1-50 with D >= Dmin and x <= 0.5: worst in-fit miss %, then miss of a solution left out")
    for Dmin,xmax in ((4,0.5),(6,0.5),(10,0.5)):
        for base in ("law","own"):
            res=[]
            for xv,vv,I,J,st,c in itertools.product(("x","y","n"),("rk","w","k"),(5,6,7,8),(3,4,5,6),(0.5,1.0),(0.35,1.0)):
                nt,ins,loo=run(1,xv,vv,base,I,J,Dmin,c,st,xmax=xmax)
                if nt<=36: res.append((max(loo[2],loo[3],loo[4],loo[5],loo[8]),nt,ins,xv,vv,I,J,st,c,loo))
            res.sort(key=lambda r:r[0])
            for r in res[:3]: print(f"D>={Dmin} {base:4s} {r[3]:2s}{r[4]:3s} I{r[5]} J{r[6]} st{r[7]} c{r[8]} terms {r[1]} in-fit {r[2]:.4f} LOO "+" ".join(f"{q}:{e:.3f}" for q,e in r[9].items()))
            res.sort(key=lambda r:r[9][1]); r=res[0]; print(f"      best for solution 1 left out: {r[3]} {r[4]} terms {r[1]} in-fit {r[2]:.4f} LOO "+" ".join(f"{q}:{e:.3f}" for q,e in r[9].items()))
