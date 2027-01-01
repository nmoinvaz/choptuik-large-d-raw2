import sys, math, json
D = sys.argv[1]; n = int(sys.argv[2]); xlo = float(sys.argv[3]); pmax = float(sys.argv[4]); reach = float(sys.argv[5])
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Source/out-ringcount/scratch")
from fcont import *
np.seterr(all="ignore")
M = FR.Metric(MET + f"s5_{D}_G1.npz")
lx = np.linspace(math.log(xlo), math.log(0.99), n); lp = np.linspace(0.0, math.log(pmax), n)
A, B = np.meshgrid(lx, lp, indexing="ij"); l0 = np.stack([A.ravel(), B.ravel()])
e, _ = FR.half(M, np.exp(l0), 0.0, 100)
F = (np.log(e) - l0).reshape(2, n, n); hx, hp = lx[1] - lx[0], lp[1] - lp[0]
ok = np.isfinite(F).all(0); starts = []
for i in range(1, n - 1):
    for j in range(1, n - 1):
        if not ok[i-1:i+2, j-1:j+2].all(): continue
        J = np.array([[F[0,i+1,j]-F[0,i-1,j], F[0,i,j+1]-F[0,i,j-1]], [F[1,i+1,j]-F[1,i-1,j], F[1,i,j+1]-F[1,i,j-1]]]) / np.array([[2*hx, 2*hp]]*2)
        if abs(np.linalg.det(J)) < 1e-12: continue
        dl = -np.linalg.solve(J, F[:, i, j])
        if abs(dl[0]) < reach*hx and abs(dl[1]) < reach*hp:
            starts.append((math.exp(lx[i]+dl[0]), math.exp(lp[j]+dl[1])))
print(D, "starts", len(starts), flush=True)
found = []
for z in starts:
    r = FR.newton(M, z, 0.0, seg=16)
    if r and r["residual"] < 1e-9 and abs(r["det"]-1) < 1e-3 and all(abs(r["X"]-f["X"]) > 1e-6*r["X"] or abs(r["P"]-f["P"]) > 1e-6*r["P"] for f in found):
        Phi, w, miss = rot_of(M, r)
        r["wind"] = w; r["miss"] = miss; found.append(r)
        print(D, "X %.7g P %.6g turns %.5f trace %.5g ccw %.4f" % (r["X"], r["P"], r["turns"], r["trace"], w), flush=True)
json.dump([{k: float(v) for k, v in f.items()} for f in found], open(f"s5net_{D}_{n}.json", "w"), indent=1)
print("done", len(found))
