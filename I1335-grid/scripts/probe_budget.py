import sys, math
from fractions import Fraction
sys.path.insert(0, "..")
import numpy as np, formula, series_digits as sd
(x,y,w,m,c0),(xg,yg,wg,mg,cg),D = formula.table_inputs()[:3]
for name,(x,y,w,m,c0),free in (("Delta",(x,y,w,m,c0),range(0,11)),("gamma",(xg,yg,wg,mg,cg),range(1,11))):
    r = sd.analyse(x,y,w,m,c0,seeds=1)
    c = r["c"]
    X = [Fraction(float(v)) for v in x]; Y=[Fraction(float(v)) for v in y]
    tol = max(abs(sum(ck*xi**k for k,ck in enumerate(c)) - yi) for xi,yi in zip(X,Y))
    print(name, "tol exact", float(tol))
    B = tol/10
    share = B/len(free)
    ps = {k: math.floor(math.log10(float(2*share*10**k))) for k in free}
    tb = lambda k,p: Fraction(10)**p/2*Fraction(1,10)**k
    tot = sum(tb(k,p) for k,p in ps.items())
    print(" R1 p:", ps, "bound", float(tot), "budget", float(B), "ratio", float(tot/B))
