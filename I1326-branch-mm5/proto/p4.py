exec(open("p2.py").read().split('if __name__=="__main__":')[0])
import numpy as np
key=(ARGV[1],ARGV[2])
d,row,out=run(key)
base=c.read(f"{d}/p.out"); _,_,a,w,Y,Z=base
def solve(Ys,Zs,num="dd",steps=30):
    c.write(f"{d}/q.in",M,J,a,w,Ys,Zs)
    t=subprocess.run([E,f"{d}/q.in",f"{d}/q.out","0","1","1",str(steps),"1e-10"],capture_output=True,text=True,env=dict(os.environ,LADDER_NUM=num),timeout=20)
    if t.returncode: return None,(t.stdout.strip().splitlines() or t.stderr.strip().splitlines() or ["?"])[-1]
    r=c.read(f"{d}/q.out"); return r, sum(l.startswith("it ") for l in t.stdout.splitlines())
def dist(Y2): return max(abs(Y2[0,1:]-Y[0,1:])/abs(Y[0,1:]))
rng=np.random.default_rng(2)
def cg(s): return (rng.standard_normal(s)+1j*rng.standard_normal(s))/np.sqrt(2)
print("Y0",np.round(Y[0],6))
for kind in ("harmonic","noise"):
    for R in (0.01,0.1,0.3,1,3,10):
        t0=time.time(); res=[]
        for trial in range(8):
            shape=(1,K) if kind=="harmonic" else Y.shape
            fY=1+R*cg(shape); fZ=fY[:len(Z)] if kind=="harmonic" else 1+R*cg(Z.shape)
            Ys,Zs=Y*fY,Z*fZ
            Ys=np.array(Ys); Zs=np.array(Zs)
            Ys[0,0]=Y[0,0]
            r,info=solve(Ys,Zs)
            res.append("fail" if r is None else ("back" if dist(r[4])<1e-6 else f"OTHER {dist(r[4]):.1e}"))
        print(kind,R,{x:res.count(x) for x in set(res)},f"{(time.time()-t0)/8:.2f}s each",info if r is None else "",flush=True)
