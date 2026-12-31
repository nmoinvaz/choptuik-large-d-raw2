"""starting rates of the seven zeros from the scan, by the line through det M's two values about each change of sign with the trend of ln|det M| taken out, and random vectors"""
import re, numpy as np
t="".join(open(f"scan64_{c}.log").read() for c in "abc")
P=sorted((float(a),float(b),1 if s=="+" else -1) for a,b,s in re.findall(r"scan ([0-9.]+) ln\|det\| (\S+) sign (\S)",t))
z=[]
for i in range(1,len(P)-2):
    (a,fa,sa),(b,fb,sb)=P[i],P[i+1]
    if sa!=sb:
        slope=np.median([(P[k+1][1]-P[k][1])/(P[k+1][0]-P[k][0]) for k in range(max(0,i-6),min(len(P)-1,i+7)) if k!=i])
        ra=1.0; rb=np.exp(fb-fa-slope*(b-a)); z.append(a+(b-a)*ra/(ra+rb))
print(len(z),[round(x,4) for x in z])
rng=np.random.default_rng(1); n=4480
for name,part in (("a",z[:3]),("b",z[3:5]),("c",z[5:])):
    with open(f"v_{name}.bin","wb") as f:
        np.array([len(part),n],"<u8").tofile(f)
        for r in part: np.concatenate([[r,0.0],rng.uniform(-1,1,n),np.zeros(n)]).astype("<f8").tofile(f)
