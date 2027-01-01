import sys, os, subprocess, pickle, numpy as np
exec(open("p1.py").read().split("# a stored map point")[0])
import miss_map as mm
def solve(a,w,Y,Z,M,J,tag):
    K=(M+1)//2
    c.write(f"{tag}.in",M,J,a,w,Y,Z)
    t=subprocess.run([E,f"{tag}.in",f"{tag}.out","0","1","1","40","1e-10"],capture_output=True,text=True,env=dict(os.environ,LADDER_NUM="dd"),timeout=60)
    if t.returncode: return None
    r=c.read(f"{tag}.out"); g=[l.split()[1:] for l in t.stdout.splitlines() if l.startswith("g ")][-1]
    return r[4],r[5],complex(float(g[0]),float(g[1]))
others=pickle.load(open("others.pkl","rb"))
def show(lbl,res,Y_ref):
    if res is None: print("   ",lbl,"no convergence"); return
    Y,Z,g=res; n=min(len(Y_ref),Y.shape[1])
    print("   ",lbl,"|Y0| 3..13",["%.3e"%v for v in abs(Y[0,1:7])],"moved %.1e"%max(abs(Y[0,1:n]-Y_ref[1:n])/abs(Y_ref[1:n])),"|g| %.1e"%abs(g),"max field %.1e"%abs(Y).max())
s=c.read("q_base.out") if os.path.exists("q_base.out") else None
for i,(a,w,r) in enumerate(others[:4]):
    _,_,_,_,Y,Z=r
    print("other",i, "|Y0|",["%.3e"%v for v in abs(Y[0,1:])])
    for M2,J2 in ((13,36),(13,52),(13,60),(17,44),(21,44)):
        Yf,Zf=(c.fit(c.extend(F,J2) if J2>44 else F,M2,J2) for F in (Y,Z))
        show(f"M {M2} J {J2}",solve(a,w,Yf,Zf,M2,J2,f"o{i}"),Y[0])
