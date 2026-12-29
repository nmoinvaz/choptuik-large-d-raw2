"""does the pull P(h) fall on one curve for all solutions when h and P are measured in the chain's own spacing?  Data: every finite-D run read so far and D = infinity."""
import sys,glob,json,numpy as np
G="~/Source/choptuik-coordinator-kit/n3/gaps/"; sys.path.insert(0,G); import twin as T; T.rows=[]; import twin2 as Q; from blind import low
import onelaw as O
R=[]
def add(k,D,p,q,known,sz):
    n=min(5,len(q)); w=(min(n-1,3),n); z1,z2=Q.run(q,1,*w),Q.run(q,2,*w); H=abs(z1.imag); s=-(((p[0]-p[1])/2)**2).real; g=z2-z1
    R.append(dict(k=k,D=D,h=H,P=H*H-s,gi=abs(g.imag),gr=g.real,g=abs(g),sh=((p[0]+p[1])/2).real-z1.real,known=known,sz=sz,s=s))
for f in sorted(glob.glob(G+"sol789/*.json")+glob.glob(G+"sol5/*.json")+glob.glob(G+"sol6/*.json")):
    j=json.load(open(f)); k,D=int(f.split("/")[-1][1:].split("_")[0]),j["D"]; L=[complex(a[0],a[1]) for a in j["list"]]; kn=max(float(v) for v in j["known"].values())
    try: p,fr,up=low(L,D); q=Q.chain(k,D,p,up)
    except IndexError: continue
    if len(q)>=3 and kn<.1 and not(k==6 and abs(D-274.684)<.01): add(k,D,p,q,kn,f"{j['J']}x{j['M']}")
for k in(5,6,7,8,9,10,11,12): d=[complex(*z) for z in O.dots[k]]; add(k,np.inf,[d[0],np.conj(d[0])],d[1:],0,"inf")
if __name__=="__main__":
    print(" k      D  size    |   h      P    | spacing re, im   | h/im   P/im^2 | h/|g|  P/|g|^2")
    for r in sorted(R,key=lambda r:(r["k"],-r["D"])): print(f"{r['k']:2d} {r['D']:8.2f} {r['sz']:7s} | {r['h']:.4f} {r['P']:.4f} | {r['gr']:.4f} {r['gi']:.4f} | {r['h']/r['gi']:.4f} {r['P']/r['gi']**2:.4f} | {r['h']/r['g']:.4f} {r['P']/r['g']**2:.4f}")
    six=[r for r in R if r["k"]==6]
    for name,u in(("plain",lambda r:1.0),("im spacing",lambda r:r["gi"]),("|spacing|",lambda r:r["g"]),("ln of the number",lambda r:np.log(r["k"])),("omega-like sqrt k",lambda r:np.sqrt(r["k"]))):
        c=sorted((r["h"]/u(r),r["P"]/u(r)**2) for r in six); X=[a for a,_ in c]; Y=[b for _,b in c]; o={}
        for r in R:
            if r["k"]!=6 and X[0]<=r["h"]/u(r)<=X[-1]: o.setdefault(r["k"],[]).append(r["P"]-np.interp(r["h"]/u(r),X,Y)*u(r)**2)
        print(f"{name:18s} misses from solution 6's curve (rms):"," ".join(f"{k}: {np.sqrt(np.mean(np.square(v))):.4f} ({np.mean(v):+.4f}, {len(v)})" for k,v in sorted(o.items())))
