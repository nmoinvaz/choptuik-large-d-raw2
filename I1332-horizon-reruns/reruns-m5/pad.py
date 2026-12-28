"""pad.py IN.txt OUT.txt M: a state of the series solver with zero harmonics added up to M, digits kept"""
import sys
t = open(sys.argv[1]).read().split(); M, J, a, w = int(t[0]), int(t[1]), t[2], t[3]; N = int(sys.argv[3]); K, L = (M + 1) // 2, (N + 1) // 2; x = t[4:]; assert len(x) == (J + 1) * 4 * K and N % 2
with open(sys.argv[2], "w") as f:
    f.write(f"{N} {J} {a}\n{w}\n")
    for i in range(2 * (J + 1)): f.write("\n".join(x[2 * K * i:2 * K * (i + 1)] + ["0"] * (2 * (L - K))) + "\n")
