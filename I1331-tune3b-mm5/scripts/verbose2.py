import sys, time, os
sys.path.insert(0, os.path.join(os.getcwd(), "solver/newmath"))
import tune_three as t
amps = t.Case.amplitudes
def loud(self, c, T, tag):
    t0 = time.time()
    a = amps(self, c, T, tag)
    v = "None" if a is None else " ".join(f"{x:+.3e}" for x in a * self.growth(T))
    print(f"  {tag} T {T} {time.time()-t0:.0f}s {v}  c " + " ".join(f"{float(x):+.6e}" for x in c), flush=True)
    return a
t.Case.amplitudes = loud
sys.argv = ["x", *sys.argv[1:]]
sys.exit(t.main())
