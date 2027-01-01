import sys, numpy as np
sys.argv = ["x"]; sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
import waves_higher as W, flow_polar as F
D = "4.5"
f = W.Fields("C:/Users/nathan/Source/out-waves4/st/s4_D%s.rts" % D)
mu = f.mu; n = 2048
t = 2 * np.pi * np.arange(n) / n
d3 = f.at(t, 0.0)[3]
rate = mu + d3.mean() / 2
k = np.arange(n // 2 + 1)
G = np.zeros(n // 2 + 1, complex); G[1:] = np.fft.rfft(d3 / 2)[1:] / (1j * k[1:])
per = np.fft.irfft(G, n)
qk = np.fft.rfft(np.exp(-per)) / (rate - 1j * k)
q = np.fft.irfft(qk, n)                                   # central proper time left is e^(-rate t) q(t)
def ser(v, tt):
    c = np.fft.rfft(v) / n; w = np.full(len(c), 2.0); w[0] = w[-1] = 1
    return (np.exp(1j * np.outer(tt, k)) @ (c * w)).real
def Up(U):                                                # U of the state (T = mu t) to -ln(-u), and its derivative
    tt = U / mu; qq = ser(q, tt); pp = ser(per, tt)
    return rate * tt - np.log(qq), np.exp(-pp) / qq / mu
T = 2 * np.pi * mu * np.arange(48) / 48
nf = F.NullFrame("C:/Users/nathan/Source/out-waves56/tab/s4_%s.npz" % D, 1024, 0.75)
print("half period: flow h %.9f, state %.9f" % (nf.h, rate * np.pi))
for xi in (0.1, 0.25, 0.45):
    U, V = T - np.log(1 + xi), T - np.log(1 - xi)
    (U1, dU), (V1, dV) = Up(U), Up(V)
    A, B = np.exp(-U1), np.exp(-V1)
    tp, xp = -np.log((A + B) / 2), (A - B) / (A + B)
    rho = f.at(T / mu, xi)[0] / mu
    pred = rho * np.sqrt(np.sinh((V1 - U1) / 2) ** 2 / (dU * dV * np.sinh((V - U) / 2) ** 2))
    rows = nf.at(xp)                                       # (48, nt)
    c = np.fft.rfft(rows, axis=1) / nf.nt; c[:, 1:] *= 2
    kk = np.arange(c.shape[1])
    val = lambda off: np.einsum("ik,ik->i", c, np.exp(1j * np.pi / nf.h * 2 * np.outer(tp + off, kk) / 2 * 1)).real
    om = 2 * np.pi / nf.h
    val = lambda off: np.einsum("ik,ik->i", c, np.exp(1j * om * np.outer(tp + off, kk))).real
    offs = nf.h * np.arange(4000) / 4000
    best = min(offs, key=lambda o: np.abs(val(o) - pred).max())
    for step in (nf.h / 4000, nf.h / 100000, nf.h / 2000000):
        near = best + step * np.linspace(-1, 1, 51)
        best = min(near, key=lambda o: np.abs(val(o) - pred).max())
    print("xi %.2f: xi' %.3f..%.3f, rho state %.4f..%.4f, predicted %.4f..%.4f, mine differs by %.1e at offset %.6f" % (xi, xp.min(), xp.max(), rho.min(), rho.max(), pred.min(), pred.max(), np.abs(val(best) - pred).max(), best))
