import sys, math, csv, numpy as np
N = "/home/nathan/Worktrees/choptuik-large-d/i1326-delay/solver/newmath"
sys.path[:0] = [N, N + "/../proof"]
import flow_rings as fr, flow_shell as fsh
rows = list(csv.DictReader(open(N + "/flow_shell_states.csv")))
print("lab D h lag arr peak  lnTratio(arr->peak) ln(R/T)_arr ln(R/T)_peak  w  1/n  s")
for r in rows:
    if not r["lag"]: continue
    lab = f"s{r['solution']}_{r['D']}_{r['grid']}"
    path = f"/home/nathan/Source/out-shellD/tab/{lab}.npz"
    M = fr.Metric(path); h = M.h; n = M.n; s = math.sqrt(n+1)
    fsh.setgrid(M.w0); st = fsh.state(path); s0 = st["s0"]
    NS = 1440; ds = h/NS
    ff = np.arange(0, 2*h, ds); gg = np.array([M.at(x % h, np.array([1.0]))[4] for x in ff]); f = 2*np.exp(-ff)/gg
    Tn = np.array([np.trapezoid(f[i:i+NS+1], dx=ds)/(1-math.exp(-h)) for i in range(NS)])
    def T(t):
        sv = s0 + t; i = (sv % h)/ds; i0 = int(i) % NS; fr_ = i - int(i)
        Tv = Tn[i0]*(1-fr_) + Tn[(i0+1) % NS]*fr_
        return Tv*math.exp(-(sv - (sv % h)))
    delay = float(r["delay"]); lag = float(r["lag"]); arr = delay - lag
    dT = math.log(T(arr)/T(delay))
    lrt = lambda t: math.log(math.exp(-(s0+t))/T(t))
    w = math.log((s+1)/(s-1))
    print(f"{lab:16s} {r['D']:>5s} {float(r['h']):.3f} lag {lag:.4f} arr {arr:.3f} pk {delay:.3f}  dlnT {dT:.4f}  {lrt(arr):.3f} {lrt(delay):.3f}  w {w:.4f} 1/n {1/n:.3f} s {s:.3f}", flush=True)
