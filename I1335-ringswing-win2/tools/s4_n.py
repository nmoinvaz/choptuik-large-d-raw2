import sys
sys.path.insert(0, "D:/choptuik-ringswing/solver/newmath")
argv, sys.argv = sys.argv, ["x", "curve"]
import ring_resonance as R
sol = R.Solution(4, argv[1])
for D in [float(d) for d in argv[2].split(",")]:
    mu, G = sol.at(D); r = R.center(R.Ham(mu, G, "ham"))
    print(f"D {D}: n {r['omega']:.4f} x {r['x']:.4f} mu {mu:.6f}" if r else f"D {D}: no ring", flush=True)
