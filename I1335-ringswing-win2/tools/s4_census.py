import sys, csv, numpy as np
sys.path.insert(0, "D:/choptuik-ringswing/solver/newmath")
argv, sys.argv = sys.argv, ["x", "curve"]
import ring_resonance as R
sol = R.Solution(4, argv[1])
def follow(D0, z, target):
    D = D0; track = [(D, z)]; step = 0.003
    while D > target + 1e-12 and step > 1e-5:
        nxt = max(target, D - step)
        g = z if len(track) < 2 else track[-1][1] + (track[-1][1] - track[-2][1]) * (nxt - D) / (D - track[-2][0])
        w = R.ring_rotation(sol, nxt, g if len(track) > 1 else z, 1.0)
        if w and np.abs(np.array([w["x"], w["y"]]) - g).max() < 0.02:
            D = nxt; z = np.array([w["x"], w["y"]]); track.append((D, z)); step = min(0.02, step * 1.4)
        else:
            step /= 2
    return D, z
for row in csv.DictReader(open(argv[2])):
    w = R.ring_rotation(sol, float(row["D"]), np.array([float(row["x"]), float(row["y"])]), 1.0)
    print("net", row["D"], f"x {w['x']:.6f} y {w['y']:.4f} tr {w['tr']:.3f} rot {w['rot']:.5f}" if w else f"not closed x {row['x']} trace {row['trace']}", flush=True)
for r in csv.DictReader(open(argv[3])):
    if r["row"] == "ring 2":
        D, z = float(r["D"]), np.array([float(r["x"]), float(r["y"])])
        for t in (3.3, 3.25, 3.225, 3.2):
            D, z = follow(D, z, t); w = R.ring_rotation(sol, D, z, 1.0)
            print("m2 unstable", D, f"x {w['x']:.6f} y {w['y']:.4f} tr {w['tr']:.4f} rot {w['rot']:.5f}" if w else "lost", flush=True)
