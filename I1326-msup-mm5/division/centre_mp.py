#!/usr/bin/env python3
"""The centre block of the sigma-model residual (centre series at nodes[0] minus the node-0 state) in mpmath at 100
digits, transcribed from matter/sigma_ms/src/model.rs `centre_series`: centre_mp.py [--mutate]
Constants either exact or rounded to double-double as a build makes them. Check: with a build's constants the block
must match that build's own quad-double residual. --mutate gives each emulation the other build's 1/det and must
exit 1. Needs the traces and the F_{old,new}_*.npz dumps beside it."""
import json
import struct
import sys

import mpmath as mp
import numpy as np

mp.mp.dps = 100
O = "/Users/nathan/Source/out-msup"
M, KC, n = 32, 80, 2
ETA = 7
f = lambda h: struct.unpack(">d", bytes.fromhex(h))[0]
dd = lambda x: (lambda h: mp.mpf(h) + mp.mpf(float(x - h)))(float(x))  # nearest double-double


def trace_consts(v):
    out = {}
    for r in (ln.split() for ln in open(f"trace_{v}_dd.txt")):
        if r[0] == "d":
            out[(r[2], int(r[1]))] = mp.mpf(f(r[4])) + mp.mpf(f(r[5]))
    return out


TR = {v: trace_consts(v) for v in ("8.2.0", "9.0.0")}
two_pi_dd = mp.mpf(6.283185307179586) + mp.mpf(2.4492935982947064e-16)


def dmat(rounded):
    out = []
    for i in range(M):
        row = []
        for j in range(M):
            with mp.workdps(40 if rounded else 100):
                v = mp.mpf(0)
                for jj, sgn in ((j, 1), (j + M, -1)):
                    if jj != i:
                        v += sgn * mp.mpf(0.5) * (-1) ** (i - jj) * mp.cot((i - jj) * mp.pi / (2 * M))
            row.append(dd(v) if rounded else +v)
        out.append(row)
    return out


DMAT = {False: dmat(False), True: dmat(True)}
Z = [mp.mpf(0)] * M
add = lambda a, b: [x + y for x, y in zip(a, b)]
sub = lambda a, b: [x - y for x, y in zip(a, b)]
mul = lambda a, b: [x * y for x, y in zip(a, b)]
sc = lambda a, s: [x * s for x in a]


def cs(x, y, k, lo=0, hi=None, w=lambda j: 1):
    out = Z
    for j in range(lo, (k if hi is None else hi) + 1):
        wj = w(j)
        out = [o + wj * a * b for o, a, b in zip(out, x[j], y[k - j])]
    return out


def residual(state, const):
    """const: which of D, two_pi, k2, idel are rounded ("" exact); idel: a build version or None"""
    d_dd, pi_dd, k2_dd, build = const
    z = np.load(state)
    z = [mp.fsum(mp.mpf(float(z[p][i])) for p in ("zh", "zl", "z2", "z3")) for i in range(len(z["zh"]))]
    D = DMAT[d_dd]
    omega = (two_pi_dd if pi_dd else 2 * mp.pi) / z[-1]
    k2 = mp.mpf(n) / ETA
    if k2_dd:
        k2 = dd(k2)
    sig, x = mp.mpf(2) ** -10, mp.mpf(0.001) * 2**10
    n1, nh = n - 1, mp.mpf(n) / 2
    q1, c0 = z[:M], z[M : 2 * M]
    v = lambda: [Z] * (KC + 1)
    pp, mm, aa, cc, qq, sn, co, a2, q2, ss, g2, sg, hs = (v() for _ in range(13))
    one = [mp.mpf(1)] * M
    aa[0], cc[0], co[0], a2[0] = one, c0, one, one
    pp[1] = sc(q1, sig)
    mm[1] = qq[1] = sn[1] = sg[1] = hs[1] = pp[1]
    invc = [1 / c for c in c0]
    for k in range(1, KC + 1):
        if k >= 2:
            co[k] = sc(cs(qq, sn, k, 1, k - 1, lambda j: j), -k2 / k)
            sn[k] = sc(cs(qq, co, k, 1, k - 1, lambda j: j), mp.mpf(1) / k)
        q2[k] = add(cs(pp, pp, k), cs(mm, mm, k))
        ss[k] = cs(sn, sn, k)
        a2[k] = cs(aa, aa, k)
        s, t3 = cs(aa, q2, k), cs(aa, a2, k)
        g2[k] = cs(a2, ss, k)
        u = cs(aa, g2, k)
        aa[k] = [(a * 0.5 + b * n - c * n1 / 2) / (k + n1) for a, b, c in zip(s, u, t3)]
        a2[k] = cs(aa, aa, k)
        cc[k] = [(a * n1 - b * 2 * n) / k for a, b in zip(cs(cc, a2, k), cs(cc, g2, k))]
        if k == 1:
            continue
        dtau = lambda h: [omega * mp.fdot(row, h) for row in D]
        dp, dm = sc(dtau(pp[k - 1]), sig), sc(dtau(mm[k - 1]), sig)
        s1p = cs(cc, pp, k, 1, k - 1, lambda i: k - i)
        s1m = cs(cc, mm, k, 1, k - 1, lambda i: k - i)
        xpx = sub(sc(pp[k - 1], (k - 1) * sig), s1p)
        xmx = add(sc(mm[k - 1], (k - 1) * sig), s1m)
        xcxp, xcxm = cs(cc, pp, k, 1, k, lambda j: j), cs(cc, mm, k, 1, k, lambda j: j)
        cp, cm = cs(cc, pp, k), cs(cc, mm, k)
        cpm = add(cp, cm)
        sg[k] = cs(sn, co, k)
        hs[k] = cs(a2, sg, k)
        ch = sc(cs(cc, hs, k), n)
        r3 = [a + b - c + d - e * nh + g for a, b, c, d, e, g in zip(dp, xpx, xcxp, cp, cpm, ch)]
        r4 = [a + b + c - d + e * nh - g for a, b, c, d, e, g in zip(dm, xmx, xcxm, cm, cpm, ch)]
        if build:
            t = TR[build]
            al, mu11, mu22, idel = t[("al", k)], t[("mu11", k)], t[("mu22", k)], t[("idel", k)]
        else:
            al = nh - nh / k
            mu11, mu22 = (1 - k) - al, (k - 1) + al
            idel = 1 / (mu11 * mu22 + al * al)
        pp[k] = [(b * -al - a * mu22) * i * idel for a, b, i in zip(r3, r4, invc)]
        mm[k] = [(a * al - b * mu11) * i * idel for a, b, i in zip(r3, r4, invc)]
        qq[k] = sc(add(pp[k], mm[k]), mp.mpf(0.5) / k)
        sn[k] = add(sn[k], qq[k])
        sg[k] = cs(sn, co, k)
        hs[k] = cs(a2, sg, k)
    out = []
    for fi, series in enumerate((pp, mm, aa, cc, qq)):
        val = Z
        for k in range(KC, -1, -1):
            val = add(sc(val, x), series[k])
        out += sub(val, z[2 * M + fi * M : 2 * M + (fi + 1) * M])
    return out


STATES = {"old": f"{O}/sm_old_eta/eta7_qd/sm_eta7_M32_qd.npz", "new": f"{O}/sm_new/eta7_qd/sm_eta7_M32_qd.npz"}
BUILD = {"8.2.0": "8.1.0-md8.2.0", "9.0.0": "9.0.0"}
fnorm = lambda F: max(abs(x) for x in F)
mutate = "--mutate" in sys.argv
bad, report = [], {}
print("emulation of each build's constants against that build's own residual, centre block (160 components)")
print("| state | constants of | build max abs F | mpmath max abs F | max abs difference |")
print("|---|---|---|---|---|")
for st, path in STATES.items():
    for ver, tag in BUILD.items():
        other = {"8.2.0": "9.0.0", "9.0.0": "8.2.0"}[ver]
        F = residual(path, (True, True, True, other if mutate else ver))
        B = np.load(f"F_{st}_{tag}.npz")["F"]
        B = [mp.fsum(mp.mpf(float(B[p, i])) for p in range(4)) for i in range(5 * M)]
        diff = fnorm(sub(F, B))
        print(f"| {st} | {ver} | {mp.nstr(fnorm(B), 3)} | {mp.nstr(fnorm(F), 3)} | {mp.nstr(diff, 3)} |", flush=True)
        if not diff < mp.mpf("1e-55"):
            bad.append(f"{st} {ver}: differs by {mp.nstr(diff, 3)}")
if not mutate:
    print("\nthe equations, constants exact except the one named; max abs F of the centre block")
    print("| constants | old state (8.2.0 solve) | new state (9.0.0 solve) |")
    print("|---|---|---|")
    rows = [("all exact", (False, False, False, None)), ("D matrix in dd", (True, False, False, None)),
            ("2 pi in dd", (False, True, False, None)), ("k2 in dd", (False, False, True, None)),
            ("1/det of 8.2.0", (False, False, False, "8.2.0")), ("1/det of 9.0.0", (False, False, False, "9.0.0"))]
    for name, const in rows:
        vals = [fnorm(residual(p, const)) for p in STATES.values()]
        print(f"| {name} | {mp.nstr(vals[0], 3)} | {mp.nstr(vals[1], 3)} |", flush=True)
print("FAIL:" if bad else "PASS: the transcription matches both builds", "; ".join(bad))
sys.exit(1 if bad else 0)
