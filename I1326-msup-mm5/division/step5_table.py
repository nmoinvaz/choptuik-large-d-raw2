#!/usr/bin/env python3
"""The planted check and c4.det of the mode matrix on the four kernels, beside task 1's old and new runs."""
import json

O = "/Users/nathan/Source/out-msup"
runs = [("old pins", f"{O}/sm_old"), ("8.2.0", "step5/8.2.0"), ("9.0.0, old dd /", "step5/ddold"),
        ("9.0.0, old qd /", "step5/qdold"), ("9.0.0", "step5/9.0.0"), ("new pins", f"{O}/sm_new")]
print("| kernel | planted dd |F| | planted max abs z-z* | qd |F| | dd dDelta | c4.det[1][2] | c4.det[2][2] |")
print("|---|---|---|---|---|---|---|")
got = {}
for name, d in runs:
    p = json.load(open(f"{d}/planted.json"))
    det = json.load(open(f"{d}/mode.json"))["c4"]["det"]
    row = (p["dd"]["F"][-1], p["dd"]["err"], p["qd"]["F"][-1], p["dd"]["dDelta"], det[1][2], det[2][2])
    got[name] = row
    print(f"| {name} | {row[0]:.3e} | {row[1]:.3e} | {row[2]:.3e} | {row[3]:+.3e} | {row[4]!r} | {row[5]!r} |")
print()
# column 2 is the quad-double |F|, the other columns come from double-double
for a, b in (("9.0.0, old dd /", "8.2.0"), ("9.0.0, old qd /", "9.0.0"), ("8.2.0", "old pins"), ("9.0.0", "new pins")):
    dd = all(got[a][i] == got[b][i] for i in (0, 1, 3, 4, 5))
    print(f"{a} vs {b}: double-double columns equal {dd}; qd |F| {got[a][2]!r} vs {got[b][2]!r}")

# det[k] = (lambda, sign, log|det M|); det 1 and 2 bracket the zero, and a line between them puts it at
# lambda_1 + (lambda_2 - lambda_1) / (1 + |det_2 / det_1|)
import math


def zero_offset(d):
    det = json.load(open(f"{d}/mode.json"))["c4"]["det"]
    return (det[2][0] - det[1][0]) / (1 + math.exp(det[2][2] - det[1][2]))


old, new = zero_offset("step5/8.2.0"), zero_offset("step5/9.0.0")
print(f"zero of det M above lambda_g: 8.2.0 {old:.4e}, 9.0.0 {new:.4e}, moved by {new - old:+.1e}")
