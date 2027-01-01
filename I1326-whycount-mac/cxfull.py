import sys, math, numpy as np
W = "/Users/nathan/Worktrees/choptuik-large-d/count/solver/newmath"; sys.path.insert(0, W); A = sys.argv; sys.argv = ["x"]
import why_count as y
sys.argv = A
arb, acb = y.flint(420)
def conv(u, v): return y.dot(u, v)
def back(a, w, K):
    b, X = y.background(a, acb(0, w), K); k, Dk = [], []
    for m in range(K):
        k.append(conv(b[:m + 1], [(acb(0, w) + 2 * i) * X[i] for i in range(m + 1)]))
    for m in range(K): Dk.append(conv(b[:m + 1], [(1 + acb(0, w) + 2 * i) * k[i] for i in range(m + 1)]))
    return b, k, Dk, [v.conjugate() for v in k], [v.conjugate() for v in Dk]
def modes(B, w, lam, K, col):
    b, k, Dk, kc, Dkc = B; lam, iw = acb(lam), acb(0, w)
    P, Q, g = [acb(col == 0)], [acb(col == 1)], [acb(0)]; RP, RQ, KP, KQ, SP, SQ = [], [], [], [], [], []
    for m in range(K):
        RP.append((lam + iw + 2 * m) * P[m]); RQ.append((lam - iw + 2 * m) * Q[m])
        KP.append(conv(b[:m + 1], RP) - conv(g, k[:m + 1])); KQ.append(conv(b[:m + 1], RQ) - conv(g, kc[:m + 1]))
        SP.append((lam + iw + 1 + 2 * m) * KP[m]); SQ.append((lam - iw + 1 + 2 * m) * KQ[m])
        P.append((conv(b[:m + 1], SP) - conv(g, Dk[:m + 1])) / (m + 1)); Q.append((conv(b[:m + 1], SQ) - conv(g, Dkc[:m + 1])) / (m + 1))
        g.append((conv(kc[:m + 1], KP) + conv(k[:m + 1], KQ)) / (m + 1))
    return P[K], Q[K]
def full(B, a, w, lam, K):
    """the determinant over that of empty space"""
    q = (a * w) ** 2 / 2; c = [modes(B, w, lam, K, j) for j in (0, 1)]; d = c[0][0] * c[1][1] - c[0][1] * c[1][0]
    for nu in (acb(lam) + acb(0, w), acb(lam) - acb(0, w)): d = d / y.scale(K, q, nu) * ((nu + 2) / 2).gamma() * ((nu + 3) / 2).gamma()
    return d
if __name__ == "__main__":
    K = int(A[1]) if len(A) > 1 else 110
    for m, gs in enumerate(y.GUESS[:int(A[2]) if len(A) > 2 else 3]):
        a, w, o = y.toy_solution(*gs, K); B = back(a, w, K); f = lambda z: full(B, a, w, z, K)
        print(m, "at the exact rates 0 1 2, next to 0.5 and 1.5:", [f"{float(abs(f(x))):.1e}" for x in (0, 1, 2, 0.5, 1.5)], flush=True)
        h = float(a * w) ** 2 / 2; c = []
        for x0 in (0.05,): c.append(y.turns(f, [x0 - 1j * (3 * float(w) + 6), h / 2 + 6 - 1j * (3 * float(w) + 6), h / 2 + 6 + 1j * (3 * float(w) + 6), x0 + 1j * (3 * float(w) + 6)], 40))
        print("   zeros with growth above 0.05:", c, flush=True)
