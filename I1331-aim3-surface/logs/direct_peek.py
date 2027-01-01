"""solution 3's state straight from the series: the cone that starts at a zero of the center derivative"""
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, sys.argv[1])
import aim_tune as AT
import aim_three as T
if __name__ == "__main__":
    s = T.Series("cone/s3_M41_J330.txt.series.npz")
    delta = 2 * np.pi / s.f.w
    g = lambda t: s.at(t, 0.0)[0]
    ts = np.linspace(0, delta, 201)
    v = [g(t) for t in ts]
    zeros = []
    for a, b, va, vb in zip(ts, ts[1:], v, v[1:]):
        if va * vb < 0:
            for _ in range(50):
                m = (a + b) / 2
                vm = g(m)
                a, b, va = (m, b, vm) if vm * va > 0 else (a, m, va)
            zeros.append(a)
    print("zeros in one period", [round(z, 8) for z in zeros], "spacing", np.diff(zeros), "delta/2", delta / 2)
    t0 = zeros[0]
    r, phi, R1, x1, c1 = T.cone_of(s, 2000, tau0=t0)
    Tc = 1 / float(s.X(s.back(np.array([s.f.w * t0 + s.shift])))[0])
    q = np.exp(-delta / 2)
    C = R1 * q / (Tc * (1 - q))
    print(f"R1 {R1:.12f} T {Tc:.12f} C {C:.8f}")
    for J in (60, 80, 100):
        f = AT._flow(J)
        F = AT.OS.at(np.array([r, phi]), phi, R1 * f.x)
        H = F - F[0]
        S = np.sign(f.D20 @ H) * H
        M, lam = AT.half_map((J, C, S))
        print(f"J {J}: D0 S {f.D0 @ S:.1e}, |M - S| {np.abs(M - S).max():.2e}, Delta {-2 * np.log(lam):.9f} ({-2 * np.log(lam) - delta:+.1e})", flush=True)
        F2 = AT.data("cone/s3_M41_J330.txt", f)
        z = AT.evolve(f, F2, stop_at=2, cutting=False)["zeros"][1]
        c2 = float(np.exp(z["ls"]) / z["gap"])
        m = C * z["gap"] / np.exp(z["ls"])
        A = AT.OS.bary(f.x, f.bw, m * f.x) @ z["S"]
        print(f"       the run's zero 1 (C {c2:.8f}) against it: {np.abs(A - S).max():.2e}")
    f = AT._flow(80)
    F = AT.OS.at(np.array([r, phi]), phi, R1 * f.x)
    S = np.sign(f.D20 @ (F - F[0])) * (F - F[0])
    print("light cone at x", AT.cone_x(f, S, C))
    np.savez("direct_J80.npz", S=S, C=C)
    with ProcessPoolExecutor(3) as ex:
        for modes in (24, 36, 48, 60):
            w = np.linalg.eigvals(AT.jacobian(80, C, S, ex, modes))
            w = w[np.argsort(-abs(w))]
            print(f"J 80 modes {modes}:", np.array2string(w[:10], precision=4, max_line_width=250), flush=True)
