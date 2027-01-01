import sys, os, subprocess, time, csv, tempfile
import gmpy2 as gm
ARGV = list(sys.argv)
exec(open("p1.py").read().split("# a stored map point")[0])
import miss_map as mm
M,J=13,44; K=7
def fwd(y0, a, w, bits):
    with gm.context(gm.get_context(), precision=bits):
        a=gm.mpfr(a); w=gm.mpfr(w); Z0=gm.mpc(0)
        odd=range(1,M+1,2); even=range(-(M+1),M+2,2)
        def mul(A,B,out):   # full harmonics, dict m->mpc, truncated
            for i,x in A.items():
                for j,y in B.items():
                    if i+j in out: out[i+j]+=x*y
        def full(h): 
            d={m:h[(m-1)//2] for m in odd}; d.update({-m:d[m].conjugate() for m in odd}); return d
        Y=[full([gm.mpc(v) for v in y0])]; Zs=[]; B=[]; E=[]; c=[{m:gm.mpc(1 if m==0 else 0) for m in even}]
        allm=[s*m for m in odd for s in (1,-1)]
        new=lambda keys:{m:gm.mpc(0) for m in keys}
        for k in range(J+1):
            cz=new(allm)
            for l in range(1,k+1): mul(c[l],Zs[k-l],cz)
            Zs.append({m:gm.mpc(1+2*k, m*w)*Y[k][m] - (2*(k-1)*Y[k-1][m] if k else 0) - cz[m] for m in allm})
            e=new(even)
            for l in range(k+1): mul(Y[l],Y[k-l],e)
            E.append({m:v/2 for m,v in e.items()})
            cE=new(even)
            for l in range(k+1): mul(c[l],E[k-l],cE)
            c.append({m:(a/2*cE[m]+2*k*c[k][m]-((k-1)*c[k-1][m] if k>1 else 0))/(k+1) for m in even})
            cb=new(allm)
            for l in range(1,k+1): mul(c[l],B[k-l],cb)
            B.append({m:gm.mpc(2+2*k, m*w)*Zs[k][m]-(2*(k-1)*Zs[k-1][m] if k else 0)-cb[m] for m in allm})
            EY=new(allm)
            for l in range(k+1): mul(E[l],Y[k-l],EY)
            Y.append({m:(a*(B[k][m]-EY[m])/2+2*k*Y[k][m]-((k-1)*Y[k-1][m] if k>1 else 0))/(k+1) for m in allm})
        return [Y[J+1][m] for m in odd]
def run(key):
    rows={(r["number"],r["ln_size"]):r for r in csv.DictReader(open("/Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv/data/miss_map.csv"))}
    row=rows[key]; w,A=float(row["omega"]),float(row["A"]); near=min((1,2,3,4,5),key=lambda n:abs(n-float(key[0])))
    _,_,a0,w0,Y0,Z0=c.read(f"{S}/n{near}.txt"); b=mm.scale(w)
    Yf,Zf=(c.fit(c.revar(c.extend(F,J),a0,b,J),M,J) for F in (Y0,Z0))
    d=tempfile.mkdtemp(dir="."); c.write(f"{d}/p.in",M,J,b,w,Yf*(A/abs(Yf[0,0])),Zf)
    t=subprocess.run([E,f"{d}/p.in",f"{d}/p.out","0","1","1","30","1e-10"],capture_output=True,text=True,env=dict(os.environ,LADDER_NUM="dd"))
    return d, row, [l for l in t.stdout.splitlines()]
if __name__=="__main__":
    d,row,out=run((ARGV[1],ARGV[2]))
    print("\n".join(out[-6:]))
    tok=open(f"{d}/p.out").read().split()
    print("M J a", tok[:3], "omega", tok[3], "\nfirst Y0 tokens", tok[4:8], "\nntok", len(tok))
    a,w=tok[2],tok[3]
    y0=None
    with gm.context(gm.get_context(),precision=400):
        y0=[gm.mpc(gm.mpfr(tok[4+2*i]),gm.mpfr(tok[5+2*i])) for i in range(K)]
    for bits in (106,212,400):
        t=time.time(); o=fwd(y0,a,w,bits); print(bits,f"{time.time()-t:.2f}s", ["%.3e"%float(abs(v)) for v in o], "first", complex(o[0]))
