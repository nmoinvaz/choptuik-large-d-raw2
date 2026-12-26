# solution 1 from passes at 1e-6 (step 2's) and at their own amplitudes: step 2's matrix values (galerkin) on every grid and weight
import sys, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_start as ns
R1 = "D:/choptuik-large-d-raw2/I1331-control-win2"
R2 = "D:/choptuik-large-d-raw2/I1331-step3-win2/s1a"
lead = {}
for cells in (2048, 4096, 8192):
    a, b = ns.galerkin(np, R1, cells), ns.galerkin(np, R2, cells)
    for name, N in a:
        for n in range(4 if name == "flat" else 1):
            u, v = a[name, N][n][0], b[name, N][n][0]
            if n == 0:
                lead[cells, name, N] = (u.real, v.real)
    worst = max((abs(a[k][0][0] - b[k][0][0]) / abs(b[k][0][0]), k) for k in a)
    print(cells, "largest relative change of the leading value", f"{worst[0]:.2e}", "at", worst[1], f"{a[worst[1]][0][0].real:.4f} -> {b[worst[1]][0][0].real:.4f}")
for cells in (2048, 4096, 8192):
    u, v = lead[cells, "flat", 8]
    print(cells, "flat N 8", f"{u:.4f} -> {v:.4f}")
u8, v8 = lead[8192, "flat", 8]; u4, v4 = lead[4096, "flat", 8]
print("(4 v8192 - v4096) / 3:", f"{(4 * u8 - u4) / 3:.4f} -> {(4 * v8 - v4) / 3:.4f}")
for lo, hi, Ns in ((7, 8, (7, 8)), (4, 6, (4, 5, 6))):
    ws = list(ns.WEIGHTS)
    for label, i in (("1e-6", 0), ("scaled", 1)):
        vals = [lead[8192, w, N][i] for w in ws for N in Ns] if lo == 7 else [lead[8192, "flat", N][i] for N in Ns]
        print(f"8192, N {lo}..{hi}, {'all weights' if lo == 7 else 'flat'}, {label}: {min(vals):.4f} to {max(vals):.4f}")
for N in (9, 10):
    print("8192, N", N, " ".join(f"{w} {lead[8192, w, N][0]:.3f}->{lead[8192, w, N][1]:.3f}" for w in ns.WEIGHTS))
