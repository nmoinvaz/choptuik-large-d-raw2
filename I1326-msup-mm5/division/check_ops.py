#!/usr/bin/env python3
"""Largest relative error of each release's quotients, in exact integer arithmetic: check_ops.py [--mutate] [N]
Runs optest/target/release/optest N (default 100000) and reads its stream. Errors are in u^4 for the quad-double
operators and u^2 for the double-double ones, u = 2^-53. --mutate moves the last part of every quotient by 1e-45
(quad-double) or 1e-27 (double-double) relative and must exit 1."""
import os
import struct
import subprocess
import sys

N = int(next((a for a in sys.argv[1:] if a.isdigit()), 100000))
mutate = "--mutate" in sys.argv
OPS = ["qd/qd", "qd/dd", "qd/f64", "dd/dd", "dd/f64"]
CLASSES = ["full", "zero", "tiny", "gaps", "signs", "pow2"]
VERSIONS = ["8.2.0", "9.0.0", "10.11.0"]
# the bounds each release states: 8.2.0 says its qd `/` is tested to 32 u^4 and dd `/` to 8 u^2
BOUND = {"qd": {"8.2.0": 32, "9.0.0": 2, "10.11.0": 2}, "dd": {"8.2.0": 8, "9.0.0": 1.001, "10.11.0": 1.001}}
SHIFT = 1300


def exact(x):
    n, d = x.as_integer_ratio()
    return n << (SHIFT - d.bit_length() + 1)


exe = os.path.join(os.path.dirname(os.path.abspath(__file__)), "optest/target/release/optest")
proc = subprocess.Popen([exe, str(N)], stdout=subprocess.PIPE)
row = struct.Struct("<32d")
bad = []
print(f"{N} operand sets per operator and class" + (", MUTATED" if mutate else ""))
for op in OPS:
    kind = op[:2]
    unit = 212 if kind == "qd" else 106
    print(f"\n{op}: largest relative error in {'u^4' if kind == 'qd' else 'u^2'} (scalar and lanes)")
    print("| class | " + " | ".join(VERSIONS) + " | lane != scalar | 9.0.0 != 10.11.0 |")
    print("|---|---|---|---|---|---|")
    for cl in CLASSES:
        worst = [0, 0, 0]  # scaled by 2^20
        lanes = changed = 0
        data = proc.stdout.read(row.size * N)
        assert len(data) == row.size * N, "short stream"
        for v in row.iter_unpack(data):
            a = sum(map(exact, v[:4]))
            b = sum(map(exact, v[4:8]))
            for i in range(3):
                s, l = v[8 + 8 * i : 12 + 8 * i], v[12 + 8 * i : 16 + 8 * i]
                lanes += s != l
                for q in (s, l) if s != l else (s,):
                    if mutate:
                        p = list(q)
                        last = 3 if kind == "qd" else 1
                        p[last] += p[0] * (1e-45 if kind == "qd" else 1e-27)
                        q = p
                    val = sum(map(exact, q))
                    err = (abs(val * b - (a << SHIFT)) << (unit + 20)) // abs(a << SHIFT)
                    if err > worst[i]:
                        worst[i] = err
            changed += v[16:24] != v[24:32]
        vals = [w / 2**20 for w in worst]
        for ver, x in zip(VERSIONS, vals):
            if not x <= BOUND[kind][ver]:
                bad.append(f"{op} {cl} {ver}: {x:.3g} > {BOUND[kind][ver]}")
        print(f"| {cl} | " + " | ".join(f"{x:.3g}" for x in vals) + f" | {lanes} | {changed} |", flush=True)
assert proc.stdout.read(1) == b"" and proc.wait() == 0
print(f"\n{'FAIL' if bad else 'PASS'}: {len(bad)} cells over the stated bound")
print("\n".join(bad[:10]))
sys.exit(1 if bad else 0)
