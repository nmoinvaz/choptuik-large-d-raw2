import sys, math, numpy as np
sys.path[:0] = ["/home/nathan/Worktrees/choptuik-large-d/i1326-delay/solver/newmath", "/home/nathan/Worktrees/choptuik-large-d/i1326-delay/solver/proof"]
import flow_rings as fr, flow_shell as fsh
path = sys.argv[1]
M = fr.Metric(path); fsh.setgrid(M.w0); n = M.n; s_ = math.sqrt(n+1); h = M.h
C = fsh.cfun(M)
st = fsh.state(path)
s0, sp, xcore = st["s0"], st["sp"], st["xcore"]
NS = 720
ss = np.linspace(0, h, NS, endpoint=False)
g1 = np.array([M.at(s, np.array([1.0]))[4] for s in ss])
# T(s) = int_s^inf 2 e^{-s'}/g1 ds'
fine = np.linspace(0, 2*h, 2*NS, endpoint=False); gg = np.array([M.at(s % h, np.array([1.0]))[4] for s in fine])
def Tleft(i):
    sel = np.arange(i, i+NS)  # s..s+h
    integ = np.trapezoid(2*np.exp(-fine[sel] )/gg[sel], fine[sel]) if False else None
T = np.zeros(NS)
ds = h/NS
f = 2*np.exp(-fine)/gg
for i in range(NS):
    seg = f[i:i+NS+1] if i+NS+1 <= len(f) else np.r_[f[i:], f[:NS+1-(len(f)-i)]*np.exp(-2*h)]
    T[i] = np.trapezoid(seg, dx=ds)/(1-math.exp(-h))
X = fsh.XX
print("D", M.D, "h", h, "s0", s0, "sp", sp, "delay", (sp-s0)%h, "xcore", xcore)
print("s-s0, Ccone, Cmax, Xpeak, rc_over_R(small X), R/T, F=T/rc")
for i in range(0, NS, 12):
    s = ss[i]
    c = C(s, X); k = int(c.argmax()); 
    xs = 0.0008
    cs = C(s, np.array([xs]))[0]
    R = math.exp(-s)
    rc = xs*R/(s_*math.sqrt(cs)) if cs > 0 else float('nan')
    print(f"{(s-s0)%h:7.3f} {C(s,np.array([1.0]))[0]:.4f} {c[k]:.4f} {X[k]:.3e} {rc/R:.4e} {R/T[i]:.4f} {T[i]/rc:.4f}")
