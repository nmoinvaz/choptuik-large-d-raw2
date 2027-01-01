from cssD import *
import time
for D, J, K in ((22, 4, 90), (12, 4, 100), (7, 3, 140)):
    n = D - 2; R = ne.roots(n, K, J, top=math.sqrt(n) - 0.02)
    for j in range(len(R)):
        for what, q, x0 in (("solution", arb(R[j]), 0.02),) + ((("halfway", (R[j] + R[j + 1]) / 2, 0.0),) if j + 1 < len(R) else ()):
            if what == "solution":   # the drift rate to 40 digits
                a, b = q - arb(1e-9), q + arb(1e-9); s = ne.sign(n, a, K)
                for _ in range(100):
                    m = ((a + b) / 2).mid(); a, b = (m, b) if ne.sign(n, m, K) == s else (a, m)
                q = ((a + b) / 2).mid()
            B = Back(n, q, K); ref = math.log(K) / (1 - float(q * q) / n); f = lambda z: B.late(z) * acb(-z * ref).exp()
            print(f"D {D} {what} {j} r {float(q):.6f} growing {wind(f, box(x0, 4, 6, 40)):.3f}", flush=True)
