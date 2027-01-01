exec(open("p2.py").read().split('if __name__=="__main__":')[0])
import numpy as np, mpmath as mp
d,row,out=run((ARGV[1],ARGV[2]))
tok=open(f"{d}/p.out").read().split(); a,w=tok[2],tok[3]
BITS=212
ctx=gm.context(gm.get_context(),precision=BITS); gm.set_context(ctx)
A=gm.mpfr(tok[4])
h0=[gm.mpfr(tok[6+i]) for i in range(2*(K-1))]
def F(h):
    y=[gm.mpc(A,0)]+[gm.mpc(h[2*i],h[2*i+1]) for i in range(K-1)]
    o=fwd(y,a,w,BITS)
    return [x for v in o[1:] for x in (v.real,v.imag)], o[0]
def jac(h,f):
    J=[]
    for j in range(len(h)):
        e=gm.mpfr("1e-40")*10.0**(-(j//2))
        hp=list(h); hp[j]+=e; fp,_=F(hp); J.append([(x-y)/e for x,y in zip(fp,f)])
    return mp.matrix([[mp.mpf(str(J[j][i])) for j in range(len(h))] for i in range(len(h))])
def newton(h,steps=12,verbose=True):
    for it in range(steps):
        f,g=F(h); Jm=jac(h,f)
        dh=mp.lu_solve(Jm,mp.matrix([mp.mpf(str(x)) for x in f]))
        h=[x-gm.mpfr(mp.nstr(dh[i],60)) for i,x in enumerate(h)]
        dist=max(abs(float(x-y)) for x,y in zip(h,h0))
        step=max(abs(float(dh[i])) for i in range(len(h)))
        if verbose: print(f"  it {it} |dh| {step:.2e} dist from ladder {dist:.2e} g {complex(g)}",flush=True)
        if step<1e-25 or step>1e3: break
    return h
mp.mp.prec=BITS
f,g=F(h0); Jm=jac(h0,f)
S=np.array([[float(Jm[i,j]) for j in range(12)] for i in range(12)])
print("column sizes",["%.1e"%x for x in np.abs(Jm.tolist() and S).max(0)])
print("row sizes",["%.1e"%x for x in np.abs(S).max(1)])
sv=mp.svd_r(Jm,compute_uv=False); print("cond raw %.1e"%float(sv[0]/sv[11]))
inv=Jm**-1
print("inverse row sizes (max sensitivity of h to F)",["%.1e"%float(max(abs(inv[i,j]) for j in range(12))) for i in range(12)])
print("polish"); t=time.time(); hs=newton(h0,4); print(f"{time.time()-t:.1f}s")
rng=np.random.default_rng(1)
for R in (0.01,0.1,0.5):
    u=rng.standard_normal((6,2)); size=[float(gm.sqrt(h0[2*i]**2+h0[2*i+1]**2)) for i in range(6)]
    h=[hs[j]+gm.mpfr(float(R*size[j//2]*u[j//2,j%2])) for j in range(12)]
    print("relative perturbation",R); t=time.time(); newton(h,10); print(f"{time.time()-t:.1f}s")
