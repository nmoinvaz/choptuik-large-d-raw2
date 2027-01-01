import sys, math, csv, numpy as np
N = "/home/nathan/Worktrees/choptuik-large-d/i1326-delay/solver/newmath"
sys.path[:0] = [N, N + "/../proof"]
import flow_rings as fr, flow_shell as fsh
rows = {(r["solution"], r["D"], r["grid"]): r for r in csv.DictReader(open(N + "/flow_shell_states.csv"))}
want = sys.argv[1:]
for key, r in rows.items():
    lab = f"s{key[0]}_{key[1]}_{key[2]}"
    if want and lab not in want: continue
    path = f"/home/nathan/Source/out-shellD/tab/{lab}.npz"
    M = fr.Metric(path); fsh.setgrid(M.w0); n = M.n; sq = math.sqrt(n+1); h = M.h
    C = fsh.cfun(M); st = fsh.state(path); s0 = st["s0"]
    delay = float(r["delay"]); lag = float(r["lag"]) if r["lag"] else float("nan")
    NS = 1440; ds = h/NS
    ts = np.arange(0, h, ds)
    xs = np.array([0.0008])
    csm = np.array([C(s0 + t, xs)[0] for t in ts])
    ff = np.arange(0, 2*h, ds); gg = np.array([M.at(x % h, np.array([1.0]))[4] for x in ff]); f = 2*np.exp(-ff)/gg
    Tn = np.array([np.trapezoid(f[i:i+NS+1], dx=ds)/(1-math.exp(-h)) for i in range(NS)])
    Fs = []
    for k, t in enumerate(ts):
        s = s0 + t; i = int(round((s % h)/ds)) % NS
        Tv = Tn[i] * math.exp(-(s - (s % h))); Rv = math.exp(-s)
        rc = 0.0008*Rv/(sq*math.sqrt(max(csm[k], 1e-30)))
        Fs.append(Tv/rc)
    Fs = np.array(Fs)
    arr = delay - lag
    idx = np.where((ts > arr - 1.2) & (ts < delay + 1.5))[0]
    j = idx[csm[idx].argmin()]
    idm = np.where((ts > arr) & (ts < delay + 1.5))[0]
    jF = idm[Fs[idm].argmax()]
    print(f"{lab}: h {h:.3f} arrival {arr:.3f} peak {delay:.3f} lag {lag:.4f} | center rev {ts[j]:.3f} (rev-arr {ts[j]-arr:+.3f}, peak-rev {delay-ts[j]:+.3f}) | Fmax {Fs[jF]:.2f} at {ts[jF]:.3f} (peak-Fmax {delay-ts[jF]:+.3f})", flush=True)
