import sys; sys.path.insert(0, "tool4"); import numpy as np, log_chain as ch, log_colloc as lc
q = np.load(sys.argv[1]); s = ch.Pieces(str(q["D"]), int(q["M"]), str(q["degrees"]), str(q["uend"]), str(q["u0"]), str(q["bend"]), cut=str(q["cut"])); y, z, l, w = (v.h for v in s.unpack(lc.DD(q["h"], q["l"]))); K = s.K; G = 720; th = 2 * np.pi * np.arange(G) / G
u = s.u.h.ravel()
for name, v in (("Y", y), ("Z", z)):
    c = v[0::2] - 1j * v[1::2]                                                     # cos and sin parts
    pw = np.abs(c)
    for pt in (0, 26, 52, 104, s.N - 20):
        a = c[:, pt]; h = 2 * np.arange(K) + 1; lo, hi = int(0.5 * K), int(0.75 * K); env = np.abs(np.exp(1j * np.outer(th, h[lo:hi])) @ a[lo:hi]); full = (np.exp(1j * np.outer(th, h)) @ a).real; e = env[:G // 2] / env.max(); cr = np.where(full[:G // 2] * np.roll(full, -1)[:G // 2] < 0)[0]
        peaks = [i for i in range(G // 2) if env[i] > env[i - 1] and env[i] >= env[(i + 1) % G] and env[i] > 0.05 * env.max()]
        print(f"{name} U {u[pt]:.1e}: share of the half period where the top band is above 0.1 of its largest {np.mean(e > 0.1):.2f}, above 0.01 {np.mean(e > 0.01):.2f}; peaks at (of half period: size)", *(f"{i / (G // 2):.2f}:{env[i] / env.max():.2f}" for i in peaks[:12]), "| zeros of the field", *(f"{i / (G // 2):.2f}" for i in cr))
