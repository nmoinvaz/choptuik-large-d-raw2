"""average of the first two dots = number rule + f(x) (omega rule - number rule), f read from the runs of solutions 7, 8, 9 known at 09:07 UTC; x = the light cone's energy"""
import numpy as np
X=[.0550,.0614,.1109,.1229,.1719,.2054,.2303,.2515,.2713]; F=[.86,.86,.70,.67,None,.54,.53,.55,.56]
P=[(x,f) for x,f in zip(X,F) if f is not None]
T={(9,314.917):(.1345,2.0148,1.9941),(9,682.33):(.0677,2.0509,2.0340),(10,127.92):(.2899,1.9056,1.8655),(10,186.746):(.2209,1.9520,1.9183),(10,314.917):(.1456,2.0007,1.9738),(10,682.33):(.0738,2.0420,2.0204)}
def f(x): return float(np.interp(x,[a for a,_ in P],[b for _,b in P]))
if __name__=="__main__":
    for (k,D),(x,a,b) in T.items(): print(f"| {k} | {D:g} | {x:.4f} | {f(x):.3f} | {a+f(x)*(b-a):.4f} | {a:.4f} | {b:.4f} |")
