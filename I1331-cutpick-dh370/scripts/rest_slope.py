import sys, numpy as np
sys.path.insert(0,"/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter")
import one_strength as OS, one_strength_plateau as P
G = OS.grid(80); lx = np.log(np.maximum(G.x, 1e-300))
Fu, gu, _ = P.uniform(10, G.x)
slu = np.gradient(Fu, lx)
print("uniform collapse slope dF/dln x: max |.| over x in (.05,1) %.4f, at x=.9 %.4f, at .99 %.4f" % (np.abs(slu[(G.x>.05)]).max(), np.interp(.9,G.x,slu), np.interp(.99,G.x,slu)))
for fn in sys.argv[1:]:
    X = np.load(fn); t = X["tr"]
    ss=[]; M=[]; E=[]
    for i,k in enumerate(X["dn"]):
        j = int(np.searchsorted(t[:,0], k)); s = t[j,3]
        F = X["dFh"][i]+X["dFl"][i]; sl = np.gradient(F, lx)
        m = (G.x>.05)
        ss.append(s); M.append(sl[m][np.abs(sl[m]).argmax()]); E.append(np.interp(.9,G.x,sl))
    ss=np.array(ss); M=np.array(M); E=np.array(E)
    w = (ss<5e-2)&(ss>1e-4)
    # sign changes and extrema of edge slope in window
    sg = np.sign(E[w]); ch = int((sg[1:]!=sg[:-1]).sum())
    ex = [(ss[w][i], E[w][i]) for i in range(1,w.sum()-1) if (E[w][i]-E[w][i-1])*(E[w][i+1]-E[w][i])<0]
    print(fn, "window s 5e-2..1e-4: max|slope| %.4f, edge(x=.9) sign changes %d, extrema:" % (np.abs(M[w]).max(), ch), " ".join("%.1e:%+.3f" % e for e in ex))
    print("   all s: max|slope| %.4f; late (s<1e-5) slope range %.4f..%.4f" % (np.abs(M).max(), M[ss<1e-5].min() if (ss<1e-5).any() else np.nan, M[ss<1e-5].max() if (ss<1e-5).any() else np.nan))
