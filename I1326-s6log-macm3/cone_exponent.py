"""The exponent of the irregular part |U - 1|^p at the light cone, and how well a polynomial in the solver's radial variable can
hold that function.

At the cone the slower characteristic S = Y + (x/n) Z, x^2 = n u, has the equation  v dS + w S_theta + q S = 0, d = u d/du,
v = 2 - w tau - 2 c/x, which vanishes there; c = exp of half the integral of E over U.  With S = (U - 1)^p s(theta), s periodic in the harmonic m:

    p = (-<q> + i m w) / <kappa>,   kappa = dv = gamma (1 - uE),     q = 1 - gamma (n/2 + uE),   gamma = c/x,   <gamma> = 1,

so  Re p = (D/2 - 2 + g) / (1 - g),  g = <gamma uE> on the cone, and Im p = m w / (1 - g).  <.> is the mean over theta.

E_N is the sum of the moduli of the Chebyshev coefficients above N of |U - 1|^p in s = ln(1 + U/u0), 0 <= U <= uend, the
variable of log_colloc.py's points; its largest value on the interval is 1.  It bounds the error of the truncated series.

The background comes from a series state put on a grid of log_colloc.py, which is imported unchanged.  Checks: the formula
against the values of p quoted in notes/LOW_D_MATH.md, kappa against the derivative of v taken on the grid, and v = 0 on the
cone.  --mutate=kappa uses 1 - 2 g for 1 - g and must exit 1.

usage: cone_exponent.py STATES_DIR OUT.jsonl [--mutate=kappa]
"""
import importlib.util
import json
import sys
import time

import mpmath as mp
import numpy as np

CODE = "/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-s6-log/solver/inner_conv/log_colloc.py"
spec = importlib.util.spec_from_file_location("lc", CODE)
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)

OUT = "/Users/nathan/Source"
UEND, GRID_N, L = "1.3", 96, 2048
AT = (36, 40, 44, 48, 56, 64, 80, 88, 96, 112)
# solution, D, state, the M and N of the solves at this D, result, p of the note
CASES = [
    (3, "7.3", "{S}/s3_D7.3_M33_J1900.txt", None, None, "works (not at this D: D 6 has no stored state)", None),
    (4, "12", OUT + "/out-1326s4low/states/s4_D12_M41_J600.txt", 57, 84, "works", 12.3),
    (4, "8", OUT + "/out-1326s4low/states/s4_D8_M57_J5000.txt", 65, 124, "works", None),
    (4, "7.5", OUT + "/out-1326s4low/states/s4_D7.5_M57_J5600.txt", 73, 148, "works", 9.1),
    (5, "10", "{S}/s5_D10_M65_J3230.txt", 57, 112, "works", 13.0),
    (6, "11", OUT + "/out-1326six/states/s6_D11_M73_J2930_a0.075.txt", 65, 88, "fails", None),
    (6, "12", OUT + "/out-1326six/states/s6_D12_M65_J2090_a0.075.txt", 65, 88, "not run", None),
    (6, "20", OUT + "/out-1326six/states/s6_D20_M57_J450_a0.062.txt", 57, 112, "fails", None),
    (6, "31", OUT + "/out-1326six/states/s6_D31_M49_J250_a0.052.txt", 49, 112, "fails", None),
]


def background(D, path, M):
    u0 = f"{lc.CENTER / lc.near_scale(D, M, UEND, path):.3g}"
    s = lc.Log(D, M, GRID_N, UEND, u0, "n1")
    x = lc.start(s, path)
    y, z, l, w = s.unpack(x)
    f = s.fields(y, z, l)
    F, E, c, h, u, H, rho = (f[i].h for i in (5, 6, 7, 8, 9, 12, 13))
    w = float(w.h[0])
    at1 = s.at1.h[0]
    lt = h * (s.a1.h * (s.Ct.h @ l.h[:, None]) + s.beta2.h * s.gt.h) / H
    x_cone = np.sqrt(s.n * h[:, 0])                                       # on the cone u = h
    c_cone, rho_cone = c @ at1, rho @ at1
    gamma = c_cone / x_cone
    uE = (u * E) @ at1
    v_cone = 2 - w * (lt @ at1) - 2 * gamma
    dc = rho_cone * ((c @ s.del_.h.T) @ at1)                               # u d/du at fixed theta
    dtau = rho_cone * ((lt @ s.del_.h.T) @ at1)
    kappa_grid = -w * dtau - 2 * (dc / x_cone - gamma / 2)
    return dict(u0=float(u0), w=w, g=float((gamma * uE).mean()), gamma=float(gamma.mean()), uE=float(uE.mean()),
                v_cone=float(np.abs(v_cone).max()), kappa_grid=float(kappa_grid.mean()))


def cheb_tails(columns):
    """columns: functions of q in (-1, 1) as lists of mpmath complex; -> |a_k|, [k, column], in double-double sums"""
    table = lc.dd([mp.cos(mp.pi * t / (2 * L)) for t in range(4 * L)])
    k, j = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")
    at = (k * (2 * j + 1)) % (4 * L)
    T = lc.DD(table.h[at], table.l[at])
    parts = lc.dd([[part for col in columns for part in (col[i].real, col[i].imag)] for i in range(L)])
    a = (T @ parts).h * (2 / L)
    return np.hypot(a[:, ::2], a[:, 1::2])


def main():
    states, out = sys.argv[1], sys.argv[2]
    mutate = "--mutate=kappa" in sys.argv[3:]
    mp.mp.dps = 40
    nodes = [mp.cos(mp.pi * (2 * j + 1) / (2 * L)) for j in range(L)]
    rows, columns, ok = [], [], True
    for solution, D, path, M, N, result, note in CASES:
        t = time.time()
        path = path.replace("{S}", states)
        with open(path) as f:
            M_state = int(f.readline().split()[0])
        b = background(D, path, min(41, M_state))
        mp.mp.dps = 40
        kappa = 1 - b["g"] * (2 if mutate else 1)
        p = (float(D) / 2 - 2 + b["g"]) / kappa
        S = mp.log1p(mp.mpf(UEND) / b["u0"])
        period = 2 * np.pi / b["w"]
        if N is None:
            M, N = M_state, int(round(2.9 * period * float(S)))
        for m in (1, M):
            im = m * b["w"] / kappa
            col = []
            for q in nodes:
                U = mp.mpf(b["u0"]) * mp.expm1((q + 1) / 2 * S)
                d = abs(U - 1)
                col.append(mp.power(d, mp.mpc(p, im)))
            columns.append(col)
        smooth = {}
        if solution == 6:
            for n in (36, 40, 44, 48, 64, 88):                                  # the radial tail of the smooth start itself
                sm = lc.Log(D, 29, n, UEND, f"{b['u0']:.3g}", "n1")
                smooth[n] = float(lc.tails(sm, lc.start(sm, path))[0])
            mp.mp.dps = 40
        rows.append(dict(smooth_tail_at=smooth, solution=solution, D=D, M=M, N=N, result=result, p_note=note, period_from_state=period, p=p,
                         kappa=kappa, im_1=b["w"] / kappa, im_M=M * b["w"] / kappa, **b))
        print(f"background {solution} D {D}: {time.time() - t:.0f} s", flush=True)
    a = cheb_tails(columns)
    tail = np.cumsum(a[::-1], axis=0)[::-1]                               # tail[k] = sum of |a_j|, j >= k
    with open(out, "w") as f:
        for i, r in enumerate(rows):
            for name, c in (("1", 2 * i), ("M", 2 * i + 1)):
                r["E_" + name] = float(tail[r["N"] + 1, c])
                below = np.nonzero(tail[1:, c] < 1e-16)[0]
                r["N16_" + name] = int(below[0]) if len(below) else None
            good = (r["p_note"] is None or abs(r["p"] - r["p_note"]) < 0.5) and abs(r["kappa"] - r["kappa_grid"]) < 1e-2
            good = good and r["v_cone"] < 1e-2 and abs(r["gamma"] - 1) < 1e-3
            r["checks"] = bool(good)
            r["E_1_at"] = {n: float(tail[n + 1, 2 * i]) for n in AT}
            ok = ok and good
            f.write(json.dumps(r) + "\n")
            print(f"{r['solution']} D {r['D']:>4} M {r['M']} N {r['N']:>3} u0 {r['u0']:.3g}  g {r['g']:.4f}  Re p {r['p']:6.2f}"
                  f" (note {r['p_note']})  kappa {r['kappa']:.4f} grid {r['kappa_grid']:.4f}  v(cone) {r['v_cone']:.0e}"
                  f"  Im p {r['im_1']:.1f}..{r['im_M']:.0f}  E_1 {r['E_1']:.0e}  E_M {r['E_M']:.0e}  N16 {r['N16_1']} {r['N16_M']}"
                  f"  {r['result']}{'' if good else '  CHECK FAILS'}")
            if r["solution"] == 6:
                print("     E_1 at N: " + "  ".join(f"{n}:{v:.0e}" for n, v in r["E_1_at"].items()))
                print("     smooth tail at N: " + "  ".join(f"{n}:{v:.0e}" for n, v in r["smooth_tail_at"].items()))
    sys.exit(0 if ok else 1)


main()
