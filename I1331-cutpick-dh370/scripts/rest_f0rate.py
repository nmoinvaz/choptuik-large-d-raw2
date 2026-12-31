import sys, numpy as np
for fn in sys.argv[1:]:
    X=np.load(fn); t=X["tr"]; ls=np.log(t[:,3]); f0=t[:,9]+t[:,10]
    print(fn)
    out=[]
    for e in np.arange(-0.2,-6.01,-0.2):
        sel=(ls<e*np.log(10))&(ls>=(e-.2)*np.log(10))
        if sel.sum()<6: continue
        out.append("%.1f:%+.3f"%(e-.1,np.polyfit(ls[sel],f0[sel],1)[0]))
    print("  "," ".join(out))
