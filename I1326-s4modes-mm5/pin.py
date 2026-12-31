"""the zero of det M inside a fine scan: ln|det| = a + b r + c r^2 + ln|r - z| fitted for z, then vectors at that rate.
pin.py LOG OUT [--plant]: --plant puts a zero at 0.63057 into made-up values and must give it back"""
import re, sys, numpy as np
P=[(float(a),float(b),s) for a,b,s in re.findall(r"scan ([0-9.]+) ln\|det\| (\S+) sign (\S)",open(sys.argv[1]).read())]
r=np.array([p[0] for p in P]); f=np.array([p[1] for p in P]); m=r.mean(); h=r[1]-r[0]
if "--plant" in sys.argv: f=-585+2100*(r-m)+300*(r-m)**2+np.log(abs(r-0.63057)); P=[(a,b,"+" if a>0.63057 else "-") for a,b in zip(r,f)]
i=next(i for i in range(len(P)-1) if P[i][2]!=P[i+1][2])
def miss(z):
    A=np.vander((r-m)/h,3); y=f-np.log(abs(r-z)); c=np.linalg.lstsq(A,y,rcond=None)[0]; return np.sum((A@c-y)**2)
a,b=r[i]+1e-9*h,r[i+1]-1e-9*h; g=np.linspace(a,b,2001)[1:-1]
for _ in range(6):
    k=int(np.argmin([miss(z) for z in g])); w=g[1]-g[0]; z=g[k]; g=np.linspace(max(a,z-w),min(b,z+w),201)[1:-1]
print(f"zero {z:.10f}, rms of the fit {np.sqrt(miss(z)/len(r)):.1e}, inside {r[i]:.6f} to {r[i+1]:.6f}")
if "--plant" in sys.argv: sys.exit(int(abs(z-0.63057)>1e-8))
n=4480
for s in (2,3):
    with open(f"v_{sys.argv[2]}{s}.bin","wb") as o:
        np.array([1,n],"<u8").tofile(o); np.concatenate([[z,0.0],np.random.default_rng(s).uniform(-1,1,n),np.zeros(n)]).astype("<f8").tofile(o)
