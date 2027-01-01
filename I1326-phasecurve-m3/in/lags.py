"""lags: half turns of each mode minus its number, from the solved rates. usage: lags.py OUTDIR... (sizes by flow_period.py center)"""
import sys, os, re, glob, json
W=os.path.expanduser("~/Worktrees/choptuik-large-d/flow5/solver/newmath"); sys.path[:0]=[W]; A=sys.argv[1:]; sys.argv=["growth_low_d.py"]
import growth_low_d as g, flow_period as fp, numpy as np, math
K=os.path.expanduser("~/Source/choptuik-coordinator-kit/rates/")
def size(p):
    D,h,u,F,t=fp.center(p); k=np.fft.fftfreq(len(F),1/len(F)); f=np.fft.fft(F); f[1:]/=1j*k[1:]*math.pi/h; f[0]=0; q=np.fft.ifft(f).real
    return D,2*h,(q.max()-q.min())/2
for b in A:
    st=next(p for p in (K+"st/"+b+".txt",K+"st2/"+b+".txt") if os.path.exists(p)); R=[]
    for l in open(K+"out/"+b+".out"):
        m=re.match(r"\s+rate (\S+) phase (\S+) ",l)
        if m and abs(float(m[2]))<1e-6 and float(m[1])>1e-6: R.append(float(m[1]))
    R=sorted(R)[1:]; D,P,A0=size(st); w=g.Wave(D,P,A0)
    print(json.dumps(dict(b=b,D=D,P=P,A=A0,rates=R,lag=[round(w.turns(v)-j,4) for j,v in enumerate(R,1)])),flush=True)
