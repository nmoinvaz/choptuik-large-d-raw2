import sys, math, numpy as np
N = "/home/nathan/Worktrees/choptuik-large-d/i1326-delay/solver/newmath"
sys.path[:0] = [N, N + "/../proof"]
import center_flip as cf, center_flow as cfl, flip_shell as fs
D = float(sys.argv[1]); kap = float(sys.argv[2]); L = float(sys.argv[3])
n = D - 2; s = math.sqrt(D - 1)
if kap == 0: kap = s
q = cf.core_table(n, kap, L + 2)
H, R = cf.from_q(n, lambda x: q(x) + 1 + cf.reversal_q(n, x - L), L + 2.0)
e = cfl.Evolution(n, H, R, N=20, rtol=1e-12)
R0 = e.R
xs = -(math.log(math.cosh(math.atanh(1/s))) - s*math.atanh(1/s))/n*(-1)  # placeholder
gq = (math.log(s/math.sqrt(n)) - s*math.atanh(1/s))/n
shell_x = -gq
print("D", D, "kappa", kap, "L", L, "R0", R0, "shell ln r", L + shell_x, "ln X shell at start", L + shell_x - math.log(R0))
l0 = None
def clock(lnx):
    lo, hi = 0.0, 200.0
    for _ in range(90):
        m = (lo+hi)/2; lo, hi = (m, hi) if fs.curve(m, n) > lnx else (lo, m)
    return (lo+hi)/2
l0 = clock(L + shell_x - math.log(R0))
print("l0", l0)
out = []
t = 0.0
while True:
    r = e.run(e.u + 0.05 / max(abs(e.omega()), 1e-9))
    p, G, Gb = e.g.terms(e.H)
    C = 1 - Gb / G; k = int(C.argmax())
    l = l0 + math.log(R0 / e.R)
    out.append((e.u, l, e.omega(), C[k], e.g.X[k], e.R))
    if r != "done" or e.u > 400 or (e.omega() < 0 and len(out) > 5 and e.u > out[-1][0] and l > l0 + 6): break
    if len(out) > 3000: break
print(r)
import pickle; pickle.dump(out, open(sys.argv[4], "wb"))
for o in out[::max(1, len(out)//80)]:
    print("u %.4f clock %.4f omega %.5f Cmax %.5f Xmax %.4e R %.4e" % o)
