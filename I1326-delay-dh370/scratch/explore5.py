import sys, math, csv, numpy as np
from scipy.integrate import solve_ivp
N = "/home/nathan/Worktrees/choptuik-large-d/i1326-delay/solver/newmath"
sys.path[:0] = [N, N + "/../proof"]
import flow_rings as fr, flow_shell as fsh
rows = list(csv.DictReader(open(N + "/flow_shell_states.csv")))
want = sys.argv[1:]
for r in rows:
    if not r["lag"]: continue
    lab = f"s{r['solution']}_{r['D']}_{r['grid']}"
    if want and lab not in want: continue
    path = f"/home/nathan/Source/out-shellD/tab/{lab}.npz"
    M = fr.Metric(path); h = M.h; fsh.setgrid(M.w0); st = fsh.state(path)
    s0 = st["s0"]; xc = st["xcore"]
    delay = float(r["delay"]); lag = float(r["lag"]); arr = delay - lag
    def rhs(s, y):
        X = max(y[0], 2e-3)
        G, GX, gb, gbX, g1 = M.at(s % h, np.array([X]))
        return [X - float(np.ravel(gb)[0]/np.ravel(g1)[0])]
    ev = lambda s, y: y[0] - 2.5e-3
    ev.terminal = True
    sa = s0 + arr
    sol = solve_ivp(rhs, (sa, sa + 6), [xc], events=ev, rtol=1e-9, atol=1e-12, max_step=0.02)
    xe = sol.y[0][-1]; se = sol.t[-1]
    tail = float(np.ravel(M.at(se % h, np.array([2.5e-3]))[2])[0]/np.ravel(M.at(se % h, np.array([2.5e-3]))[4])[0])
    dsn = (se - sa + xe/(tail - xe)) if sol.status == 1 else float('nan')
    y0 = rhs(sa, [xc])[0]
    print(f"{lab:14s} D {r['D']:>5s} lag {lag:.4f} xcore {xc:.4f} dX/ds0 {y0:+.4f} ray to center ds {dsn:.4f} (status {sol.status}) ratio ds/lag {dsn/lag:.3f}", flush=True)
