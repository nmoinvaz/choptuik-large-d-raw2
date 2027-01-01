#!/usr/bin/env python3
"""mix.py A B OUT PERIOD: the state A + t (B - A), with t set so that its period is PERIOD. A and B are states on one grid; the header,
D included, is A's. A start whose fields and period both moved off A's."""
import struct
import sys

import numpy as np

from clean import read


def period(v):
    m = (len(v) - 1) // 70
    return 2 * np.pi * (2 * v[-1, 0] + v[m:2 * m, 0].mean())


def main(a, b, out, target):
    (head, va), (hb, vb) = read(a), read(b)
    assert [s for s in head if not s.startswith("D ")] == [s for s in hb if not s.startswith("D ")], "not one grid"
    t = (float(target) - period(va)) / (period(vb) - period(va))
    change = t * ((vb[:, 0] - va[:, 0]) + (vb[:, 1] - va[:, 1]))
    hi, lo = va[:, 0], va[:, 1]
    s = hi + change
    u = s - hi
    err = (hi - (s - u)) + (change - u) + lo
    top = s + err
    v = np.column_stack([top, err - (top - s)])
    assert abs(period(v) - float(target)) < 1e-9, "the period missed"
    with open(out, "w") as f:
        f.write("\n".join(head) + "\n")
        for x, y in v:
            f.write(f"{struct.pack('>d', x).hex()} {struct.pack('>d', y).hex()}\n")
    print(f"mix: t {t:.6f}, period {period(va):.9f} -> {period(v):.9f}, largest change {np.abs(change).max():.1e} -> {out}")


if __name__ == "__main__":
    main(*sys.argv[1:5])
