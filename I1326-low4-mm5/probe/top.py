import sys, numpy as np
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/low4/solver/rt")
from rt_shoot import read
for path in sys.argv[1:]:
    h, p = read(path)
    M = h["M"]; z = p[0]; K = len(h["nodes"])
    V = z[3 * M:3 * M + 7 * K * M].reshape(K, 7, M)
    t = 2 * np.pi * np.arange(M) / M
    top = 0
    for i in range(K):
        for f in range(7):
            odd = f >= 5
            F = np.abs(np.fft.fft(V[i, f] * (np.exp(-0.5j * t) if odd else 1)))
            k = 2 * np.fft.fftfreq(M, 1 / M) + (1 if odd else 0)
            top = max(top, F[np.abs(k) > 0.75 * M].max() / F.max())
    print(f"{path}: top quarter {top:.1e}")
    G = np.zeros((K, 7, M // 2 + 1))
    for i in range(K):
        for f in range(7):
            odd = f >= 5
            F = np.abs(np.fft.fft(V[i, f] * (np.exp(-0.5j * t) if odd else 1)))
            for j in range(M):
                jj = min(j, M - j)
                G[i, f, jj] = max(G[i, f, jj], F[j] / F.max())
    print("  by harmonic 0,8,..,128:", " ".join("%.0e" % G[:, :, j].max() for j in range(0, M // 2 + 1, 4)))
    print("  top quarter by node:", " ".join("%.0e" % G[i, :, 48:].max() for i in range(K)))
