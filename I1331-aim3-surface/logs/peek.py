"""evolve solution 3's cone uncut on two grids and print each zero: gap ratio, Delta of the half-echo map, residual M(S) - S"""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1])
import aim_tune as AT
for J in (60, 80, 100):
    f = AT._flow(J)
    F = AT.data("cone/s3_M41_J330.txt", f)
    r = AT.evolve(f, F, stop_at=5, cutting=False)
    z = r["zeros"]
    print(f"J {J}: {r['why']}, end {r['end']:.9f}, gap ratios " + " ".join(f"{b['gap'] / a['gap']:.6f}" for a, b in zip(z, z[1:]))
          + f" (exp(-Delta/2) {np.exp(-3.396245950236 / 2):.6f}), peaks " + " ".join(f"{q['peak']:.4f}" for q in z))
    for i, q in enumerate(z):
        C = float(np.exp(q["ls"]) / q["gap"])
        try:
            M, lam = AT.half_map((J, C, q["S"]))
        except RuntimeError as e:
            print("  zero", i, e)
            continue
        print(f"  zero {i}: C {C:.6f}, |M(S)-S| {np.abs(M - q['S']).max():.2e}, Delta {-2 * np.log(lam):.8f}, largest phi {np.abs(q['S']).max():.5f}"
              + (f", |S - S_prev| {np.abs(q['S'] - z[i - 1]['S']).max():.2e}" if i else ""))
