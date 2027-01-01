exec(open("p4.py").read().split('for kind in')[0])
import pickle
found=[]
for R in (1,3):
    for kind in ("harmonic","noise"):
        for trial in range(40):
            shape=(1,K) if kind=="harmonic" else Y.shape
            fY=1+R*cg(shape); fZ=fY if kind=="harmonic" else 1+R*cg(Z.shape)
            Ys,Zs=np.array(Y*fY),np.array(Z*(fZ[:len(Z)] if kind!="harmonic" else fZ)); Ys[0,0]=Y[0,0]
            try: r,info=solve(Ys,Zs)
            except subprocess.TimeoutExpired: continue
            if r is not None and dist(r[4])>1e-6:
                y0=r[4][0]
                if not any(max(abs(y0-f[0]))<1e-6*max(abs(y0)) for f in found):
                    g=[l for l in subprocess.run([E,f"{d}/q.out",f"{d}/q2.out","0","1","1","5","1e-10"],capture_output=True,text=True,env=dict(os.environ,LADDER_NUM="dd")).stdout.splitlines() if l.startswith("g ")][-1]
                    found.append((y0,g,r)); print(R,kind,"|Y0|",["%.2e"%v for v in abs(y0)],g,"|fields| max per harmonic",["%.1e"%v for v in abs(r[4]).max(0)],flush=True)
print(len(found),"distinct others")
print("stored |Y0|",["%.2e"%v for v in abs(Y[0])])
pickle.dump([(a,w,f[2]) for f in found],open("others.pkl","wb"))
