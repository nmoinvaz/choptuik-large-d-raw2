"""what the first Newton step on solution 3's fixed point looks like"""
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, sys.argv[1])
import aim_tune as AT
if __name__ == "__main__":
    J = 80
    f = AT._flow(J)
    z = AT.evolve(f, AT.data("cone/s3_M41_J330.txt", f), stop_at=2, cutting=False)["zeros"][1]
    S, C = z["S"], float(np.exp(z["ls"]) / z["gap"])
    M, lam = AT.half_map((J, C, S))
    r = M - S
    print("D0 S", f.D0 @ S, "D0 M", f.D0 @ M)
    with ProcessPoolExecutor(3) as ex:
        for modes in (20, 24, 30):
            B, P = AT.basis(f, modes)
            A = AT.jacobian(J, C, S, ex, modes)
            w = np.linalg.eigvals(A)
            w = w[np.argsort(-abs(w))]
            c = np.linalg.solve(A - np.eye(len(A)), P @ r)
            print(f"modes {modes}: |r| {abs(r).max():.2e}, outside the basis {abs(r - B @ (P @ r)).max():.2e}, step {abs(B @ c).max():.2e}, "
                  f"D0 step {f.D0 @ (B @ c):.2e}, factors", np.array2string(w[:9], precision=4), flush=True)
        B, P = AT.basis(f, 24)
        A = AT.jacobian(J, C, S, ex, 24)
        d = -B @ np.linalg.solve(A - np.eye(len(A)), P @ r)
        for s in (1e-3, 1e-2, 0.1, 0.3, 1.0):
            try:
                M1, l1 = AT.half_map((J, C, S + s * d))
            except RuntimeError as e:
                print(s, e)
                continue
            print(f"s {s}: |M - S| {abs(M1 - S - s * d).max():.3e}, Delta {-2 * np.log(l1):.8f}")
