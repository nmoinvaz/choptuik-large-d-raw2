import sys, math, numpy as np
N = "/home/nathan/Worktrees/choptuik-large-d/i1326-delay/solver/newmath"
sys.path[:0] = [N, N + "/../proof"]
import center_flip as cf, center_flow as cfl, flip_shell as fs
def clock(lnx, n):
    lo, hi = 0.0, 300.0
    for _ in range(100):
        m = (lo+hi)/2; lo, hi = (m, hi) if fs.curve(m, n) > lnx else (lo, m)
    return (lo+hi)/2
def run(D, kap, L):
    n = D - 2; s = math.sqrt(D - 1)
    if kap == 0: kap = s
    q = cf.core_table(n, kap, L + 2)
    H, R = cf.from_q(n, lambda x: q(x) + 1 + cf.reversal_q(n, x - L), L + 2.0)
    e = cfl.Evolution(n, H, R, N=20, rtol=1e-12)
    R0 = e.R
    shell_x = -(math.log(s/math.sqrt(n)) - s*math.atanh(1/s))/n
    l0 = clock(L + shell_x - math.log(R0), n)
    out = []
    while True:
        r = e.run(e.u + 0.05/max(abs(e.omega()), 1e-9))
        p, G, Gb = e.g.terms(e.H); C = 1 - Gb/G
        l = l0 + math.log(R0/e.R)
        X = e.g.X
        m = X < 0.9
        k = int(np.where(m, C, -1).argmax())
        out.append((l, e.omega(), C[k], X[k], e.R, float(C[m][0])))
        if r != "done" or len(out) > 4000 or (e.omega() < 0 and l > l0 + 5): break
    return n, out
if __name__ == "__main__":
    D = float(sys.argv[1]); L = float(sys.argv[2]); kap = float(sys.argv[3]) if len(sys.argv) > 3 else 0
    n, out = run(D, kap, L)
    a = np.array(out)
    j = int(a[:, 1].argmax())
    print(f"D {D} L {L} kappa {kap or math.sqrt(D-1):.4f} steps {len(out)} omega max {a[j,1]:.3f} at clock {a[j,0]:.4f} | core C(X<0.9) at that time {a[j,2]:.5f} at X {a[j,3]:.4f}; max over run of core C {a[:,2].max():.5f} at clock {a[a[:,2].argmax(),0]:.4f} X {a[a[:,2].argmax(),3]:.4f}")
    Xc = a[j, 3]; lnx = math.log(Xc)
    print("  lag_iso (omega max minus shell clock at X of core max):", a[j,0] - clock(lnx, n))
