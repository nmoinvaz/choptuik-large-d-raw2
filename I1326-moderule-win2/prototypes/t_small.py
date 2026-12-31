# the branch-point integral with G = (2 z/pi^2) ln^2(8/z) kept whole (no expansion in 1/L)
import mpmath as mp
mp.mp.dps = 25
for k, om, L, near in ((20, 7.962646, 7.561, 0.0714), (100, 15.415, 8.901, 0.0494)):
    L = mp.mpf(L)
    h = lambda x: x*(1 - mp.log(x)/L)**2
    x2 = mp.findroot(lambda x: h(x) + 1j, -1j)
    def root(x):
        s = mp.sqrt(h(x)*(h(x) + 1j))
        return s if abs(s - h(x) - 0.5j) <= abs(-s - h(x) - 0.5j) or abs(x) < 0.3 else -s
    f = lambda x: root(x) - h(x) - 0.5j
    for X in (mp.e**(L/2), mp.e**(0.7*L)):
        Q = mp.quad(lambda t: f(x2 + t*t*(1 - x2))*2*t*(1 - x2), [0, 0.5, 1]) + mp.quad(f, mp.linspace(1, 10, 4) + mp.linspace(30, X, 8))
        Q -= mp.quad(lambda t: (h(t*x2) + 0.5j)*x2, [0, 0.5, 1])
        val = 4*mp.pi/L**2*Q.imag
        print(k, "X", mp.nstr(X, 4), "branch-point integral", mp.nstr(val, 6), "pi^2/4L^2", mp.nstr(mp.pi**2/(4*L*L), 6), "x2", mp.nstr(x2, 4))
