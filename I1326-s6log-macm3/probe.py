"""The first Newton step of log_colloc.py from a series state: its size, where it sits, the smallest singular values of the
Jacobian, and what damped steps do.  log_colloc.py is imported unchanged.

usage: probe.py NAME STATE D M N TABLE_PERIOD [--newton=K] [--svd] [--damped] [--mutate=left]    (uend 1.3, u0 auto)
  --newton=K  K steps with the damping of log_colloc's newton
  --svd       smallest singular values of R J (R the row scaling of the solver's factors) by inverse iteration in
              double-double; checked by v_i . d = -(u_i . R r)/sigma_i for the five smallest, d from the solver's own
              solve.  --mutate=left takes the next left vector and must exit 1
  --damped    five steps of 0.1 times the Newton step
One record per run is appended to probe.jsonl.  Step shares are shares of the squared Euclidean norm of the step.
"""
import importlib.util
import json
import resource
import sys

import numpy as np

CODE = "/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-s6-log/solver/inner_conv/log_colloc.py"
spec = importlib.util.spec_from_file_location("lc", CODE)
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)

UEND = "1.3"


def shares(s, d, x=None):
    """d: float vector of unknowns -> shares of |d|^2 by radius (y and z), by harmonic (y and z), ln h and w"""
    half, total = s.nf // 2, float(d @ d)
    yz = d[:half].reshape(2 * s.K, s.N + 1) ** 2 + d[half:s.nf].reshape(2 * s.K, s.N + 1) ** 2
    U = np.ravel(s.u.h)
    regions = {"U<=0.5": U <= 0.5, "0.5<U<0.95": (U > 0.5) & (U < 0.95), "|U-1|<=0.05": np.abs(U - 1) <= 0.05, "U>1.05": U > 1.05}
    m = 2 * (np.arange(2 * s.K) // 2) + 1
    bands = {"m=1": m == 1, "m=3..9": (m >= 3) & (m <= 9), "m=11..21": (m >= 11) & (m <= 21), "m>=23": m >= 23}
    extra = {}
    if x is not None:
        q = x[:half].reshape(2 * s.K, s.N + 1) ** 2 + x[half:s.nf].reshape(2 * s.K, s.N + 1) ** 2
        extra["relative"] = {k: float(np.sqrt(yz[:, v].sum() / q[:, v].sum())) for k, v in regions.items()}
    return dict(**extra, radius={k: float(yz[:, v].sum() / total) for k, v in regions.items()},
                points={k: int(v.sum()) for k, v in regions.items()},
                harmonic={k: float(yz[v].sum() / total) for k, v in bands.items()},
                lnh=float(d[s.nf:-1] @ d[s.nf:-1] / total), w=float(d[-1] ** 2 / total))


def smallest(s, f, J, d, shift, k=8, passes=6, keep=None):
    """the k smallest singular triplets of R J, R the row scaling of the solver's factors, by inverse iteration with
    double-double solves; checked against the solver's own step d"""
    DD, F = lc.DD, lc.Factors(J, 2 * s.K + 30)
    n = len(f.h)
    A = J @ DD(np.eye(n))
    A = DD(A.h * F.r[:, None], A.l * F.r[:, None])
    At = A.T
    U, V = DD(F.U), F.V
    lu = lambda b: lc.scipy.linalg.lu_solve(F.lu, b, trans=1, check_finite=False)

    def refine_t(B):
        X, last = DD(lu(B.h)), np.inf
        size = np.abs(X.h).max(0)
        for _ in range(12):
            e = lu((B - At @ X - V.T @ (U.T @ X)).h)
            now = (np.abs(e).max(0) / size).max()
            X = X + e
            if now < 1e-29 or not now < 0.1 * last:
                break
            last = now
        assert now < 1e-22, f"transposed refinement stalls at {now:.0e}"
        return X

    def small(C, q):
        t = [lc.md.dd_solve(C.h, C.l, np.ascontiguousarray(q.h[:, j]), np.ascontiguousarray(q.l[:, j]))[:2]
             for j in range(q.h.shape[1])]
        return DD(np.stack([v[0] for v in t], 1), np.stack([v[1] for v in t], 1))

    Y = refine_t(V.T)
    Ct = DD(np.eye(Y.shape[1])) - U.T @ Y

    def inverse(B):
        x = F.refine(B)[0]
        return x + F.X @ small(F.C, V @ x)

    def inverse_t(B):
        x = refine_t(B)
        return x + Y @ small(Ct, U.T @ x)

    Qv = np.linalg.qr(np.random.default_rng(1).normal(size=(n, k)))[0]
    history = []
    for _ in range(passes):
        Qu = np.linalg.qr(inverse_t(DD(Qv)).h)[0]
        Z = inverse(DD(Qu)).h
        Qv, big, W = np.linalg.svd(Z, full_matrices=False)
        sigma = 1 / big                                                    # increasing
        history.append(sigma[:5].copy())
    right, left = Qv, Qu @ W.T
    v = np.random.default_rng(2).normal(size=n)
    for _ in range(40):
        v = At.h @ (A.h @ (v / np.linalg.norm(v)))
    r = DD(f.h * F.r, f.l * F.r)
    along = np.array([float((DD(left[None, :, i + shift]) @ DD(r.h[:, None], r.l[:, None])).h[0, 0]) for i in range(5)])
    predicted = -along / sigma[:5]
    if keep is not None:
        keep.update(right=right, sigma=sigma, row_scaling=F.r)
    true = right[:, :5].T @ d.h
    miss = float(np.abs(predicted - true).max() / np.abs(true).max())
    part = (right.T @ d.h) ** 2 / (d.h @ d.h)
    return dict(largest=float(np.sqrt(np.linalg.norm(v))), smallest=[float(q) for q in sigma[:5]],
                last_change=float(np.abs(history[-1] / history[-2] - 1).max()),
                residual_norm=float(np.linalg.norm(r.h)),
                residual_along=[float(abs(q) / np.linalg.norm(r.h)) for q in along],
                step_along=[float(q) for q in true], predicted=[float(q) for q in predicted],
                share_of_five=float(part[:5].sum()), share_of_eight=float(part.sum()),
                vectors=[shares(s, right[:, i]) for i in range(3)], check_miss=miss, check=bool(miss < 1e-2))


def step(s, x):
    f, J = s.res(x, True)
    d = lc.Factors(J, 2 * s.K + 30).solve(-f)
    a, nf = np.abs(f.h), s.nf
    residual = [float(a[:nf // 2].max()), float(a[nf // 2:nf].max()), float(a[nf:-1].max())]
    return f, J, d, residual


def main():
    name, path, D, M, N, table = sys.argv[1:7]
    options = sys.argv[7:]
    u0 = f"{lc.CENTER / lc.near_scale(D, M, UEND, path):.3g}"
    s = lc.Log(D, int(M), int(N), UEND, u0, "n1")
    x = lc.start(s, path)
    s.join(x)
    f, J, d, residual = step(s, x)
    record = dict(name=name, D=D, M=int(M), N=int(N), u0=float(u0), table=float(table), start_period=float(s.period(x)),
                  start_residual=residual, first_step=float(d.max()), first_step_norm=float(np.linalg.norm(d.h)),
                  first=shares(s, d.h, x.h))
    print(f"{name}: start residual Y {residual[0]:.1e} Z {residual[1]:.1e} cone {residual[2]:.1e}; first step "
          f"{record['first_step']:.2e} (norm {record['first_step_norm']:.2e})", flush=True)
    print("  first step: " + json.dumps(record["first"]), flush=True)
    ok = True
    if "--svd" in options:
        record["svd"] = smallest(s, f, J, d, 1 if "--mutate=left" in options else 0)
        ok = record["svd"]["check"]
        print("  svd: " + json.dumps(record["svd"]), flush=True)
    for kind, count in (("damped", 5 if "--damped" in options else 0),
                        ("newton", next((int(o.split("=")[1]) for o in options if o.startswith("--newton=")), 0))):
        if not count:
            continue
        z, record[kind] = x, []
        for it in range(count):
            _, _, d, residual = step(s, z)
            big = float(d.max())
            lam = 0.1 if kind == "damped" else min(1.0, 0.1 / abs(d.h[-1]), 5.0 / big)
            z = z + d * lam
            record[kind].append(dict(residual=max(residual), step=big, damping=float(lam), period=float(s.period(z))))
            print(f"  {kind} {it + 1}: residual {max(residual):.1e} step {big:.2e} damping {lam:.2g} period {s.period(z):.10f}", flush=True)
        if kind == "newton":
            off = float(s.period(z)) / float(table) - 1
            print(f"  off the table's period {table} by {off:+.1e}", flush=True)
    record["peak_GB"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**30
    print(f"  peak {record['peak_GB']:.2f} GB", flush=True)
    if "--mutate=left" not in options:
        with open("probe.jsonl", "a") as out:
            out.write(json.dumps(record) + "\n")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
