import csv, math, sys, itertools, numpy as np
R="~/wallform/"
ST={int(r["solution"]):float(r["Delta"]) for r in csv.DictReader(open(R+"solver/inner_conv/data/ladder_law_states.csv"))}
rows={}
for r in csv.DictReader(open(R+"hp/data/solutions_all_D.csv")):
    if r["best"]=="1" and r["grade"]=="solved" and r["D"] not in("inf",""): rows[(int(r["solution"]),float(r["D"]))]=float(r["Delta"])
for r in csv.DictReader(open(R+"solver/inner_conv/data/limit_miss_table.csv")):
    if r["suspect"]!="1": rows.setdefault((int(r["solution"]),float(r["D"])),float(r["Delta_solved"]))
for r in csv.DictReader(open(R+"solver/newmath/period_all_unseen.csv")): rows[(int(r["solution"]),float(r["D"]))]=float(r["Delta_solved"])
B=np.array([(k,D,d) for (k,D),d in sorted(rows.items()) if D>2.9 and D<1e5])
def thin(B,n=70):
    out=[]
    for k in sorted(set(B[:,0])):
        s=B[B[:,0]==k]; s=s[np.argsort(s[:,1])]; t=np.log(s[:,1]-2.8); g=np.linspace(t[0],t[-1],n); out.append(s[sorted({int(np.argmin(abs(t-a))) for a in g})])
    return np.vstack(out)
INF=np.array([ST[k] for k in range(101) if k in ST]) if False else None
def model(Dmin,C=15.0,c=0.5,c2=0.5,I=7,J=6,stair=1.0,own=True,cn=0.0,pv=0.5):
    b=thin(B[B[:,1]>=Dmin]); k,D,d=b.T; n=D-2; d8=np.array([ST[int(q)] for q in k])
    base=np.sqrt(d8**2+(C*k/n**1.5/(1+cn/n**2))**2); t=np.log(d/base)
    x=k/n; u=x/(x+c); v=(1/k+c2/n)**pv
    um=u.max(); v0,v1=v.min(),v.max(); ch=np.polynomial.chebyshev.chebval
    tm=[(i,j) for j in range(J+1) for i in range(1,int(I-stair*j+1e-9)+1)]
    P=np.array([(u/um)*ch(2*u/um-1,[0]*(i-1)+[1])*ch(2*(v-v0)/(v1-v0)-1,[0]*j+[1]) for i,j in tm]).T
    f=lambda m: np.linalg.lstsq(P[m],t[m],rcond=1e-13)[0]
    r=100*(P@f(np.ones(len(k),bool))-t); loo={}
    for q in (1,2,3,4,5,8,11):
        m=k!=q; e=100*(P[~m]@f(m)-t[~m]); loo[q]=float(abs(e).max())
    return len(tm),float(abs(r).max()),loo,(k,D,r)
if __name__=="__main__":
    print(len(B),"rows")
    for Dmin in (6,5,4,3.5,3.1):
        res=[]
        for C,c,c2,(I,J,st),cn,pv in itertools.product((12.,15.),(0.3,0.8,2.),(0,0.3,1.,3.),((6,5,1.),(7,6,1.),(7,5,.5),(8,7,1.)),(0,1.5),(0.5,1.0)):
            nt,ins,loo,_=model(Dmin,C,c,c2,I,J,st,cn=cn,pv=pv); 
            if nt<=40: res.append((ins,max(v for q,v in loo.items() if q>1),nt,loo,(C,c,c2,I,J,st,cn,pv)))
        res.sort(key=lambda r:r[1])
        for r in res[:2]: print(f"D>={Dmin}: all solutions, {r[2]} numbers, worst in fit {r[0]:.4f}%, left out "+" ".join(f"{q}:{e:.3f}" for q,e in r[3].items()),r[4])
        res.sort(key=lambda r:r[0]); r=res[0]; print(f"   best in fit: {r[2]} numbers {r[0]:.4f}%, left out "+" ".join(f"{q}:{e:.3f}" for q,e in r[3].items()),r[4])
