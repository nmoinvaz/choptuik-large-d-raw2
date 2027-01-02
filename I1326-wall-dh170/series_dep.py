import math, sys
def load(path):
    t = open(path).read().split()
    dim, h, S = float(t[2]), float(t[4]), int(float(t[6]))
    i = 7; sp = [float(x) for x in t[i:i+9]]; i += 9; k = int(sp[8]); P = []
    for _ in range(S):
        mm = int(t[i+1]); i += 2
        v = [float(t[i+2*q]) for q in range(mm)]; i += 2*mm
        P.append(v[mm-k:])
    return dim+2, h, k, P
D = "walkG/in3/s3_%s_G1.txt"
st = [load(D % d) for d in ("19.1863","19.4863","19.6863","19.7613")]
piece = int(sys.argv[1]) if len(sys.argv) > 1 else 0
x = [s[0] for s in st]; k = st[0][2]
def lin(xs, ys, at): return ys[0] + (ys[1]-ys[0])*(at-xs[0])/(xs[1]-xs[0])
print("piece", piece, "D", x, "h", [s[1] for s in st])
print("j  c(19.7613)  err_lin_c  err_lin_lnc")
for j in (0, 5, 10, 20, 30, 40, 49):
    c = [s[3][piece][j] for s in st]
    e1 = lin(x[1:3], c[1:3], x[3]) - c[3]
    if all(v != 0 and v*c[0] > 0 for v in c):
        e2 = math.copysign(math.exp(lin(x[1:3], [math.log(abs(v)) for v in c[1:3]], x[3])), c[3]) - c[3]
    else: e2 = float("nan")
    print(j, "%.4e %.3e %.3e" % (c[3], e1, e2))
