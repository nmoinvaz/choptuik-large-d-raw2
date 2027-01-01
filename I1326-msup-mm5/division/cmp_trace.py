#!/usr/bin/env python3
"""First values of two traces (patch_trace.py) that differ, in computation order, exactly: cmp_trace.py A B [--out F]
q lines are quad-double lane values (bar 1e-60 relative), d lines double-double constants (any bit)."""
import json
import struct
import sys
from fractions import Fraction

f = lambda h: struct.unpack(">d", bytes.fromhex(h))[0]
A, B = ([ln.split() for ln in open(p)] for p in sys.argv[1:3])
assert [r[:4] for r in A] == [r[:4] for r in B], "the two traces do not list the same values"
val = lambda parts: sum(Fraction(f(h)) for h in parts)
rel = lambda a, b: 0.0 if a == b else float(abs(a - b) / max(abs(a), abs(b)))
first, nd, nq, worst = {}, 0, 0, {}
for i, (a, b) in enumerate(zip(A, B)):
    kind, k, name, lane = a[:4]
    r = rel(val(a[4:]), val(b[4:]))
    if kind == "d" and a[4:] != b[4:]:
        nd += 1
        first.setdefault("d", (i, a, b, r))
    if kind == "q":
        worst[name] = max(worst.get(name, 0.0), r)
        if r > 1e-60:
            nq += 1
            first.setdefault("q", (i, a, b, r))
print(f"{len(A)} values, {nd} double-double constants differ in bits, {nq} quad-double lane values differ by > 1e-60")
for kind, (i, a, b, r) in sorted(first.items(), key=lambda kv: kv[1][0]):
    print(f"first {kind}: line {i + 1}: order k = {a[1]}, {a[2]}, lane {a[3]}, relative {r:.3e}")
    print("  A", " ".join(f(h).hex() for h in a[4:]))
    print("  B", " ".join(f(h).hex() for h in b[4:]))
print("largest relative difference by name:", " ".join(f"{n}:{v:.1e}" for n, v in worst.items()))
if "--out" in sys.argv:
    i = first["q"][0]
    k, lane = A[i][1], A[i][3]
    rows = lambda T: {r[2]: [f(h).hex() for h in r[4:]] for r in T if r[1] == k and (r[3] == lane or r[0] == "d")}
    json.dump({"k": int(k), "lane": int(lane), "name": A[i][2], "A": rows(A), "B": rows(B)},
              open(sys.argv[sys.argv.index("--out") + 1], "w"), indent=1)
