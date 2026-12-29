from ev2 import *
import pickle,sys
res=pickle.load(open('~/outallform/scratch/scan1.pkl','rb'))
w,nt,args=[r for r in res if r[1]<=45][0]
print(w,nt,args)
base,xs,k0,c,c3,c2,pv,I,J,L,st,sl=args
S=Set(4); tm=tset(I,J,L,st,sl); t=basetarget(S,base); u,v,e=basis_vars(S,c,c2,pv,c3,k0,xs); P=T(u,v,e,tm)
for it in (0,10,50):
    co=lawson(P,t,it); r=100*(P@co-t); print("lawson",it,abs(r).max(),"rms",np.sqrt((r**2).mean()))
for q in sorted(set(S.kk)):
    m=S.kk==q; i=np.argmax(abs(r[m])); print(q,m.sum(),f"max {abs(r[m]).max():.4f} at D {S.D[m][i]:.3f}")
co=lawson(P,t,0); r=100*(P@co-t)
import csv
meta={}
for rr in csv.DictReader(open("hp/data/solutions_all_D.csv")):
    if rr["best"]=="1" and rr["grade"]=="solved" and rr["D"] not in ("inf",""): meta[(int(rr["solution"]),float(rr["D"]))]=(rr["method"],rr["error"],rr["M"])
o=np.argsort(-abs(r))[:20]
for i in o: print(int(S.k[i]),S.D[i],f"{r[i]:+.4f}",meta.get((int(S.k[i]),S.D[i])))
