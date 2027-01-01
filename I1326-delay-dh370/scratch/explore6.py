import sys, math, csv, numpy as np
N = "/home/nathan/Worktrees/choptuik-large-d/i1326-delay/solver/newmath"
sys.path[:0] = [N, N + "/../proof", "/home/nathan/Source/out-delay/scratch"]
import flow_rings as fr, flow_shell as fsh
from ss_cpk import cpk
rows = list(csv.DictReader(open(N + "/flow_shell_states.csv")))
want = sys.argv[1:]
for r in rows:
    lab = f"s{r['solution']}_{r['D']}_{r['grid']}"
    if lab not in want: continue
    path = f"/home/nathan/Source/out-shellD/tab/{lab}.npz"
    M = fr.Metric(path); fsh.setgrid(M.w0); n = M.n; sq = math.sqrt(n+1); h = M.h
    C = fsh.cfun(M); st = fsh.state(path); s0 = st["s0"]
    delay = float(r["delay"]); lag = float(r["lag"]); arr = delay - lag
    NS = 720; ds = h/NS
    ff = np.arange(0, 2*h, ds); gg = np.array([M.at(x % h, np.array([1.0]))[4] for x in ff]); f = 2*np.exp(-ff)/gg
    Tn = np.array([np.trapezoid(f[i:i+NS+1], dx=ds)/(1-math.exp(-h)) for i in range(NS)])
    xs = np.array([0.0008])
    ts = np.arange(0, h, ds)
    Fs = []
    for t in ts:
        s = s0 + t; i = int(round((s % h)/ds)) % NS
        Tv = Tn[i]*math.exp(-(s - (s % h)))
        c = max(float(C(s, xs)[0]), 1e-30)
        Fs.append(Tv*sq*math.sqrt(c)/(0.0008*math.exp(-s)))
    Fs = np.array(Fs)
    Fa = np.interp(arr, ts, Fs); Fp = np.interp(delay, ts, Fs)
    w = (ts > arr - 0.3) & (ts < min(delay + 2.0, h - 0.05)); j = np.where(w)[0][Fs[w].argmax()]
    lo = (ts > arr - 1.0) & (ts < delay); jm = np.where(lo)[0][Fs[lo].argmin()]
    print(f"{lab} D {r['D']} lag {lag:.4f} cpeak {float(r['cpeak']) if 'cpeak' in r else float('nan'):.4f} Fmin {Fs[jm]:.2f} at {ts[jm]:.3f} F(arr) {Fa:.2f} F(peak) {Fp:.2f} Fmax {Fs[j]:.2f} at {ts[j]:.3f} peak-tFmax {delay-ts[j]:+.3f} Cfam(Fp) {cpk(n, Fp)[0]:.5f} Cfam(Fmax) {cpk(n, Fs[j])[0]:.5f} cpeak_state {st['cpeak']:.5f}", flush=True)
