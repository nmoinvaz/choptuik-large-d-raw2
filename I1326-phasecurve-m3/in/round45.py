import sys, os, csv, json
W=os.path.expanduser("~/Worktrees/choptuik-large-d/flow5/solver/newmath"); sys.path[:0]=[W]; sys.argv=["growth_low_d.py"]
import growth_low_d as g, numpy as np
K=os.path.expanduser("~/Source/choptuik-coordinator-kit/"); T=[]
SZ={(float(r["D"]),int(r["solution"])):(2*float(r["half_period"]),float(r["size"])) for r in csv.DictReader(open(K+"p022.csv"))}
D4={5:[.417735,.652394,.939053,1.207469,1.531106,1.839706,2.235456,2.608410,3.287906]}
# solutions 2 to 4 at D 4 from the repository's table, grid c or a
R={}
for r in csv.DictReader(open(os.path.expanduser("~/Source/choptuik-large-d/solver/newmath/growth_low_d.csv"))):
    if float(r["D"])==4 and abs(float(r["phase"]))<1e-6 and r["grid"].startswith("16,") and float(r["rate"])>float(r["cone_rate"])+.01: R.setdefault(int(r["solution"]),[]).append(float(r["rate"]))
for k,v in R.items(): D4[k]=sorted(v)
for k,v in sorted(D4.items()):
    if (4.0,k) in SZ: T.append((4,k,SZ[4.0,k],v))
for l in open(K+"rates/lags.json"):
    r=json.loads(l)
    if r["D"] in (5,6) and r["rates"]: T.append((int(r["D"]),int(r["b"][1]),(r["P"],r["A"]),r["rates"]))
w0=csv.writer(open(K+"rates/round45.csv","w",newline=""),lineterminator="\n"); w0.writerow("D solution mode rate lag".split()); Q={}
for D,k,(P,A),v in T:
    o=g.Wave(D,P,A); q=[o.turns(x)-j for j,x in enumerate(v,1)]; print(D,k,len(v)," ".join(f"{x:.3f}:{y:.3f}" for x,y in zip(v,q)))
    for j,(x,y) in enumerate(zip(v,q),1): w0.writerow([D,k,j,f"{x:.9f}",f"{y:.5f}"]); Q.setdefault((D,j%2),[]).append((x,y,k,j==2*k-1))
for (D,o),p in sorted(Q.items()):
    for lo in (3,4):
        p1=np.array([(x,y) for x,y,k,top in p if k>=lo and not top])
        if len(p1)>=4:
            c=np.polyfit(p1[:,0],p1[:,1],2); e=p1[:,1]-np.polyval(c,p1[:,0]); print(f"D {D} {'odd ' if o else 'even'} solutions {lo}+: {len(p1)} modes, lowest at rate {-c[1]/2/c[0]:.3f} (n/2 = {(D-2)/2}), lowest lag {np.polyval(c,-c[1]/2/c[0]):.3f}, curvature {c[0]:.3f}, largest miss {abs(e).max():.4f}")
