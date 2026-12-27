#!/usr/bin/env python3
"""Angles between the smallest right singular vector v1 of R J (vec.py) and three directions, with a random-field control.

usage: overlap.py vec/ > overlap_table.md   [--mutate=harmonic | --mutate=control | --mutate=gam]

The solver scales rows only (R), so its unknowns are compared as they are: the overlap is |v.t|/(|v||t|), Euclidean in x.
(a) t = the time shift: d/dtheta of y, z and ln h, and for the bent radius (gam depends on theta, and is fixed)
    the term -(beta2 h gam' / H) U d/dU of y and z.  Check: the shift is a symmetry of the equations, so R J t is the
    time shift of R f; the mismatch over |R J t| is below 1e-2, phase row left out.
(b) dx/dD at D 12 from series states at other D, put on the D 12 grid; two stencils.
(c) |U - 1|^p with p(m) = Re p + i m Im p of cone.jsonl, real and imaginary part, one pair for each field and harmonic part,
    cut to the points within 0.05 of the cone or outside; the overlap is that with the span of all of them.
Control: 200 random fields, degree 7 in the solver's radial variable in each part, each part with the norm of v1's part.
Check: the median overlap of the control with (a) and (b) is below 0.5.
--mutate=harmonic drops the factor m in (a); --mutate=control hands the check v1 with noise as the random field;
--mutate=gam builds the Jacobian without the bend, and the run stops at |R J v1|.  All three exit 1.
"""
import importlib.util
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("lc", "/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-s6-log/solver/inner_conv/log_colloc.py")
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)
SEED = {6: "D12_M65_J2090_a0.075.txt", 4: "D12_M41_J600.txt"}
S6, S4 = "/Users/nathan/Source/out-1326six/states/s6_", "/Users/nathan/Source/out-1326s4low/states/s4_"
NEIGHBORS = {6: {11: S6 + "D11_M73_J2930_a0.075.txt", 11.5: S6 + "D11.5_M49_J1770_a0.075_at.txt",
                 12.5: S6 + "D12.5_M49_J1490_a0.075_at.txt", 13: S6 + "D13_M65_J1490_a0.075.txt"},
             4: {11: S4 + "D11_M49_J840.txt", 12.5: S4 + "D12.5_M41_J520.txt", 13: S4 + "D13_M41_J480.txt"}}
mutate = next((o.split("=")[1] for o in sys.argv[2:] if o.startswith("--mutate=")), None)
cone = {(r["solution"], r["D"]): r for r in map(json.loads, open(os.path.join(HERE, "cone.jsonl")))}


def unit(a):
    return a / np.linalg.norm(a)


def angle(c):
    return float(np.degrees(np.arccos(min(1.0, c))))


def dtheta(s, x, v):
    """the time shift of v (laid out as x, or as the residual without its phase row) about the state x"""
    half = s.nf // 2
    m = np.ones(s.K) if mutate == "harmonic" else 2 * np.arange(s.K) + 1
    mu = np.ones(s.K) if mutate == "harmonic" else 2 * np.arange(1, s.K + 1)
    y, z, l, _ = s.unpack(lc.DD(x))
    fields = s.fields(y, z, l)
    h, H, rho = (fields[i].h for i in (8, 12, 13))
    bend = s.beta2.h * h * s.gt.h * rho / H                              # [line, point]
    t = np.zeros_like(x)
    for at in (0, half):
        f = v[at:at + half].reshape(2 * s.K, s.N + 1)
        g = np.empty_like(f)
        g[::2], g[1::2] = -m[:, None] * f[1::2], m[:, None] * f[::2]
        g -= s.P.h @ (bend * (s.B.h @ (f @ s.del_.h.T)))
        t[at:at + half] = g.ravel()
    l, g = v[s.nf:s.nf + s.L], t[s.nf:s.nf + s.L]
    g[1::2], g[2::2] = -mu * l[2::2], mu * l[1::2]
    return t


def irregular(s, record):
    """spans for the parts of y and z: [inner or outer][part] -> orthonormal columns"""
    U = np.ravel(s.u.h)
    r = np.abs(U - 1)
    spans = {}
    for name, mask in (("within 0.05", r <= 0.05), ("outside 0.05", r > 0.05)):
        spans[name] = []
        for part in range(2 * s.K):
            m = 2 * (part // 2) + 1
            phase = m * record["im_1"] * np.log(np.where(r > 0, r, 1))
            B = np.stack([r ** record["p"] * np.cos(phase), r ** record["p"] * np.sin(phase)], 1) * mask[:, None]
            B = B / np.maximum(np.linalg.norm(B, axis=0), 1e-300)
            u, sv, _ = np.linalg.svd(B, full_matrices=False)
            spans[name].append(u[:, sv > 1e-8 * sv[0]])
    return spans


def on_spans(s, spans, v):
    half = s.nf // 2
    total = 0.0
    for at in (0, half):
        f = v[at:at + half].reshape(2 * s.K, s.N + 1)
        total += sum(float(np.sum((Q.T @ f[part]) ** 2)) for part, Q in enumerate(spans))
    return float(np.sqrt(total) / np.linalg.norm(v))


def fields(s, v, rng):
    """a random smooth field with the norm of v in each part"""
    U = np.ravel(s.u.h)
    q = np.log1p(U / float(s.u0)) / np.log1p(float(s.uend) / float(s.u0))
    T = np.polynomial.chebyshev.chebvander(2 * q - 1, 7)
    half = s.nf // 2
    out = np.zeros_like(v)
    for at in (0, half):
        f = v[at:at + half].reshape(2 * s.K, s.N + 1)
        g = rng.normal(size=(2 * s.K, 8)) @ T.T
        out[at:at + half] = (g * (np.linalg.norm(f, axis=1) / np.linalg.norm(g, axis=1))[:, None]).ravel()
    l = rng.normal(size=s.L)
    out[s.nf:-1] = l * np.linalg.norm(v[s.nf:-1]) / np.linalg.norm(l)
    out[-1] = v[-1] * rng.choice([-1, 1])
    return out


ok = True
rows, notes, controls, others = [], [], [], []
for solution in (6, 4):
    q = np.load(os.path.join(sys.argv[1], f"s{solution}_D12_N64.npz"))
    s = lc.Log("12", int(q["M"]), int(q["N"]), "1.3", str(q["u0"]), "n1")
    seed = (S6 if solution == 6 else S4) + SEED[solution]
    start = lc.start(s, seed)
    x, v1, five = q["x"], q["right"][:, 0], q["right"][:, :5]
    assert np.abs(start.h - x).max() < 1e-13, "not the grid and start of the vectors"
    if mutate == "gam":
        s.bends([0.0])
    s.join(start)
    f, J = s.res(start, True)
    t = dtheta(s, x, x)
    R = q["row_scaling"]
    image = np.linalg.norm((J @ lc.DD(v1[:, None])).h[:, 0] * R)          # v1 is float64, so rounding level
    print(f"solution {solution}: |R J v1| = {image:.1e}", file=sys.stderr)
    assert image < 1e-12, "not the Jacobian of the vectors"

    def product(a):
        return (J @ lc.DD(a[:, None])).h[:-1, 0] * R[:-1]

    rng = np.random.default_rng(1)
    shift = dtheta(s, x, f.h[:-1])[:-1] * R[:-1]
    Jt, other = product(t), product(fields(s, v1, rng))
    miss = np.linalg.norm(Jt - shift) / np.linalg.norm(Jt)
    ok &= miss < 1e-2
    lever = abs(x[0]) / np.abs(x[:s.nf // 2]).max()
    notes.append(f"| solution {solution} | {np.abs(s.gam).max():.1e} | {np.linalg.norm(Jt) / np.linalg.norm(t):.1e} | "
                 f"{np.linalg.norm(other) / np.linalg.norm(v1):.1e} | {miss:.1e} | {'ok' if miss < 1e-2 else 'FAIL'} | {lever:.2f} |")

    states = {12: x}
    for D, path in NEIGHBORS[solution].items():
        other = lc.Log(f"{D:g}", int(q["M"]), int(q["N"]), "1.3", str(q["u0"]), "n1")
        other.bends(s.gam)
        other.bend = "1"                                                  # keeps start() on D 12's gam
        states[D] = lc.start(other, path).h
    if solution == 6:
        near, far, labels = states[12.5] - states[11.5], (states[13] - states[11]) / 2, ("D 11.5, 12.5", "D 11, 13")
    else:
        h1, h2 = 1.0, 0.5
        near = (h1**2 * states[12.5] - h2**2 * states[11] + (h2**2 - h1**2) * x) / (h1 * h2 * (h1 + h2))
        far, labels = (states[13] - states[11]) / 2, ("D 11, 12, 12.5", "D 11, 13")
    moved = max(np.linalg.norm(a - x) / np.linalg.norm(x) for a in states.values())
    spans = irregular(s, cone[(solution, "12")])
    targets = [("(a) d/dtheta", lambda v: abs(v @ unit(t)) / np.linalg.norm(v)),
               (f"(b) d/dD, {labels[0]}", lambda v: abs(v @ unit(near)) / np.linalg.norm(v)),
               (f"(b) d/dD, {labels[1]}", lambda v: abs(v @ unit(far)) / np.linalg.norm(v)),
               ("(a) and (b) together", lambda v: np.linalg.norm(np.linalg.qr(np.stack([t, near], 1))[0].T @ v) / np.linalg.norm(v)),
               ("(c) irregular, within 0.05", lambda v: on_spans(s, spans["within 0.05"], v)),
               ("(c) irregular, outside 0.05", lambda v: on_spans(s, spans["outside 0.05"], v))]
    draws = [fields(s, v1, rng) if mutate != "control" else unit(v1) + 0.1 * unit(fields(s, v1, rng)) for _ in range(200)]
    if mutate == "control":
        t, near, far = v1.copy(), v1.copy(), v1.copy()
    for name, overlap in targets:
        c, random = float(overlap(v1)), [float(overlap(d)) for d in draws]
        if name.startswith(("(a) d", "(b)")):
            ok &= np.median(random) < 0.5
        rows.append(f"| solution {solution} | {name} | {c:.4f} | {angle(c):.1f} | {np.median(random):.4f} | "
                    f"{max(random):.4f} | {angle(max(random)):.1f} |")
    for name, a in (("v1", v1), ("the state x", x), ("d/dtheta", t), (f"d/dD, {labels[0]}", near)):
        others.append(f"| solution {solution} | {name} | {on_spans(s, spans['outside 0.05'], a):.4f} |")
    spread = [float(np.linalg.norm(five.T @ unit(a))) for a in draws]
    controls.append(f"| solution {solution} | random field, median and max | {np.median(spread):.4f}, {max(spread):.4f} |")
    for name, a in (("the state x", x), ("d/dtheta", t), (f"d/dD, {labels[0]}", near)):
        controls.append(f"| solution {solution} | {name} | {float(np.linalg.norm(five.T @ unit(a))):.4f} |")
    controls.append(f"| solution {solution} | largest change of the state between the D states, over its norm | {moved:.2f} |")

print("Overlap with v1, the smallest right singular vector of R J (D 12, M 41, N 64, at the series seed).\n")
print("| case | direction | overlap | angle, deg | control median | control max | least control angle |")
print("|---" * 7 + "|")
print("\n".join(rows))
print("\nThe time shift t, phase row left out: its image, and its mismatch with the shift of the residual.\n")
print("| case | max gam | R J t over t | same, random field | mismatch over R J t | check | y cos(theta) at the center over max of y |")
print("|---" * 7 + "|")
print("\n".join(notes))
print("\nThe other way round: the share of the direction's length inside the span of the five smallest vectors.\n")
print("| case | direction | length inside |")
print("|---" * 3 + "|")
print("\n".join(controls))
print("\nThe span of (c), outside 0.05, on other fields: whether that overlap singles v1 out.\n")
print("| case | field | overlap |")
print("|---" * 3 + "|")
print("\n".join(others))
print(f"\nchecks: {'pass' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
