import sys, os, subprocess, time, csv, numpy as np
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv")
import ladder_climb as c
S="/Users/nathan/Source/out-branch/states_alt/I1326-dseries-dh610/states"; E="/Users/nathan/Source/out-branch/target/release/ladder"
M,J=13,44; K=(M+1)//2; G=(3*M+5)//2
th=np.pi*np.arange(G)/G
mo=np.arange(1,M+1,2); me=np.arange(0,M+2,2)
# odd fields: coefficients (Re Y_m, Im Y_m), field = 2 Re sum Y_m e^{i m th}
Go=np.concatenate([2*np.cos(np.outer(th,mo)),-2*np.sin(np.outer(th,mo))],1)        # coef -> grid
Po=np.linalg.pinv(Go)
Ge=np.concatenate([np.ones((G,1)),2*np.cos(np.outer(th,me[1:])),-2*np.sin(np.outer(th,me[1:]))],1)
Pe=np.linalg.pinv(Ge)
def dth(m):  # derivative on (re, im) coefficients
    n=len(m); D=np.zeros((2*n,2*n))
    D[:n,n:]=-np.diag(m); D[n:,:n]=np.diag(m); return D
Do=dth(mo)
def forward(y0,a,w):
    """y0: (B, 2K) coefficients of Y at the center; returns coefficients of Y_(J+1), (B, 2K)"""
    B=len(y0); n=J+1
    Y=np.zeros((J+2,B,2*K)); Z=np.zeros((n,B,2*K))
    gY=np.zeros((J+2,B,G)); gZ=np.zeros((n,B,G)); gc=np.zeros((J+2,B,G)); gE=np.zeros((n,B,G)); gB=np.zeros((n,B,G))
    ce=np.zeros((J+2,B,len(Pe))); 
    ce[0,:,0]=1; gc[0]=1
    Y[0]=y0; gY[0]=y0@Go.T
    I=np.eye(2*K)
    for k in range(n):
        L1=(1+2*k)*I+w*Do; L2=(2+2*k)*I+w*Do
        conv=lambda A,Bv,lo,hi: np.einsum("lbg,lbg->bg",A[lo:hi+1],Bv[k-hi:k-lo+1][::-1]) if hi>=lo else 0.0
        z=Y[k]@L1.T - (2*(k-1)*Y[k-1] if k else 0)
        if k: z=z-conv(gc,gZ,1,k)@Po.T
        Z[k]=z; gZ[k]=z@Go.T
        e=(conv(gY,gY,0,k)@Pe.T)/2; gE[k]=e@Ge.T
        cE=conv(gc,gE,0,k)@Pe.T
        cn=a/2*cE+2*k*ce[k]-((k-1)*ce[k-1] if k>1 else 0)
        ce[k+1]=cn/(k+1); gc[k+1]=ce[k+1]@Ge.T
        b=Z[k]@L2.T-(2*(k-1)*Z[k-1] if k else 0)
        if k: b=b-conv(gc,gB,1,k)@Po.T
        gB[k]=b@Go.T
        EY=conv(gE,gY,0,k)@Po.T
        y=b-EY+4*k/a*Y[k]-(2*(k-1)/a*Y[k-1] if k>1 else 0)
        Y[k+1]=y*a/(2*(k+1)); gY[k+1]=Y[k+1]@Go.T
    return Y[J+1]
def pack(Y0): return np.concatenate([Y0.real,Y0.imag])
def ladder_held(Yf,Zf,a,w,num="dd"):
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        c.write(f"{d}/p.in",M,J,a,w,Yf,Zf)
        t=subprocess.run([E,f"{d}/p.in",f"{d}/p.out","0","1","1","30","1e-10"],capture_output=True,text=True,env=dict(os.environ,LADDER_NUM=num))
        if t.returncode: return None,t.stdout
        r=c.read(f"{d}/p.out"); g=[l.split()[1:] for l in t.stdout.splitlines() if l.startswith("g ")][-1]
        return r,(float(g[0]),float(g[1]))
# a stored map point: x = 3.0, r = 0, started from solution 3
rows=list(csv.DictReader(open("/Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv/data/miss_map.csv")))
for key in [("3.000000","0.000000"),("3.000000","-1.200000"),("0.500000","0.000000")]:
    row=[r for r in rows if (r["number"],r["ln_size"])==key][0]
    w,A=float(row["omega"]),float(row["A"])
    import miss_map as mm
    near=min((1,2,3,4,5),key=lambda n:abs(n-float(key[0])))
    s=c.read(f"{S}/n{near}.txt"); _,_,a0,w0,Y0,Z0=s
    b=mm.scale(w)
    Yf,Zf=(c.fit(c.revar(c.extend(F,J),a0,b,J),M,J) for F in (Y0,Z0))
    t=time.time(); r,g=ladder_held(Yf*(A/abs(Yf[0,0])),Zf,b,w); tl=time.time()-t
    Ys=r[4]
    y0=pack(Ys[0])[None,:]
    t=time.time(); out=forward(y0,b,w)[0]; tf=time.time()-t
    cout=out[:K]+1j*out[K:]
    print(key,"a",b,"ladder g",g,"stored",row["g_re"],row["g_im"],f"{tl:.2f}s")
    print("  Y00",Ys[0,0],"A",A,"forward Y_(J+1):",cout,f"{tf*1000:.1f}ms")
    print("  ratio g/Y_(J+1,1)", complex(*g)/cout[0], " Y0 harmonics", np.abs(Ys[0]))
