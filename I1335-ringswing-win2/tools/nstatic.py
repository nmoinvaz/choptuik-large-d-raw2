import sys, numpy as np
sys.path.insert(0,'D:/choptuik-ringswing/solver/newmath'); argv=sys.argv; sys.argv=['x']
import ring_resonance as R
sol=R.Solution(int(argv[1]),argv[2])
for D in [float(v) for v in argv[4:]]:
    mu,G=sol.at(D)
    r=R.center(R.Ham(mu,G,argv[3]))
    print(f'{argv[3]} D {D:.4f} n {r["omega"] if r else float("nan"):.6f} x {r["x"] if r else 0:.6f} y {r["x"]*r["p"] if r else 0:.6f}')
