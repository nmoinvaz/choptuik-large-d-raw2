#!/usr/bin/env python3
"""Each build's quotient on the operands the residual divides, against the exact quotient (Fraction of the parts):
judge.py [--mutate]. Writes operands.json. --mutate moves one part of each 9.0.0 result by 1e-45 relative (qd) or
1e-25 (dd) and must exit 1."""
import json
import struct
import sys
from fractions import Fraction

f = lambda h: struct.unpack(">d", bytes.fromhex(h))[0]
val = lambda p: sum(Fraction(f(h)) for h in p)
hexes = lambda p: [f(h).hex() for h in p]
T = {v: [ln.split() for ln in open(f"trace_{v}_dd.txt")] for v in ("8.2.0", "9.0.0")}
U4, U2 = Fraction(1, 2**212), Fraction(1, 2**106)
mutate = "--mutate" in sys.argv
pick = lambda v, kind, name: {(r[1], r[3]): r[4:] for r in T[v] if r[0] == kind and r[2] == name}


def nudge(q, size):
    return q * (1 + Fraction(size))


fails, out = [], {}
# qd: invc = one / c0, the first value whose bits differ
c0 = pick("9.0.0", "q", "c0")
worst = {}
for v in T:
    errs = []
    for (k, lane), parts in pick(v, "q", "invc").items():
        d, q = val(c0[("0", lane)]), val(parts)
        if mutate and v == "9.0.0":
            q = nudge(q, "1e-45")
        errs.append((abs(q * d - 1) / U4, k, lane, parts))
    worst[v] = max(errs)
    print(f"qd 1/c0, {len(errs)} values, {v}: largest relative error {float(worst[v][0]):.3e} u^4")
if worst["9.0.0"][0] > 2:
    fails.append("qd 1/c0 of 9.0.0 exceeds 2 u^4")
lane = worst["9.0.0"][2]
out["qd 1/c0"] = {"lane": int(lane), "numerator": [(1.0).hex()], "denominator": hexes(c0[("0", lane)]),
                  **{v: hexes(pick(v, "q", "invc")[("2", lane)]) for v in T}}
# dd: idel = DD::ONE / det, the order-k constant of the centre series
det = pick("9.0.0", "d", "det")
assert det == pick("8.2.0", "d", "det")
worst, rows = {}, []
for v in T:
    idel = pick(v, "d", "idel")
    errs = []
    for key, parts in idel.items():
        q = val(parts)
        if mutate and v == "9.0.0":
            q = nudge(q, "1e-25")
        errs.append((abs(q * val(det[key]) - 1) / U2, int(key[0])))
    worst[v] = max(errs)
    rows.append(dict((k, e) for e, k in errs))
    print(f"dd 1/det, {len(errs)} orders, {v}: largest relative error {float(worst[v][0]):.3f} u^2 (order {worst[v][1]})")
differ = [int(k) for (k, ln), p in pick("8.2.0", "d", "idel").items() if p != pick("9.0.0", "d", "idel")[(k, ln)]]
better = sum(rows[1][k] < rows[0][k] for k in differ)
print(f"of the {len(differ)} orders whose bits differ, 9.0.0 is closer to the exact quotient at {better}")
if worst["9.0.0"][0] > 1 + Fraction(1, 2**40):
    fails.append("dd 1/det of 9.0.0 exceeds u^2")
k = str(worst["8.2.0"][1]) if str(worst["8.2.0"][1]) in map(str, differ) else str(differ[0])
out["dd 1/det"] = {"k": int(k), "numerator": [(1.0).hex()], "denominator": hexes(det[(k, "0")]),
                   **{v: hexes(pick(v, "d", "idel")[(k, "0")]) for v in T}}
if not mutate:
    json.dump(out, open("operands.json", "w"), indent=1)
print("FAIL:" if fails else "both 9.0.0 quotients within the release's bounds", "; ".join(fails))
sys.exit(1 if fails else 0)
