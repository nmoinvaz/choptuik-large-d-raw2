#!/usr/bin/env python3
"""mixbase.py T A.txt B.txt OUT: the start (1 - T) A + T B of two base files of one_strength.py, taken at equal r/R1 (rows r phi Sh with
a first line `# R1 value`), values by the 12-point Lagrange of one_strength.at.  mixbase.py selftest [--mutate=swap]: T = 0 returns A's rows
to 1e-9 and T = 1 B's (--mutate=swap exchanges the two files and must fail, exit 1)."""
import sys

import numpy as np

sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter")
import one_strength as OS


def load(path):
    OS.INDIR[0] = "."
    OS._BASES.pop(path, None)
    return OS.base(path)


def mix(t, A, B):
    (Ba, Ra), (Bb, Rb) = load(A), load(B)
    R = (1 - t) * Ra + t * Rb
    xi = (1 - t) * Ba[0] / Ra + t * Bb[0] / Rb
    cols = [(1 - t) * OS.at(Ba, Ba[k], xi * Ra) + t * OS.at(Bb, Bb[k], xi * Rb) for k in (1, 2)]
    return R, xi * R, cols


def selftest(kw):
    A, B = "in/cone/s1_c_2.txt", "in/cone/s2_c_2.txt"
    if kw.get("mutate") == "swap":
        A, B = B, A
    ok = True
    for t, P in ((0.0, "in/cone/s1_c_2.txt"), (1.0, "in/cone/s2_c_2.txt")):
        R, r, cols = mix(t, A, B)
        Bp, Rp = load(P)
        d = max(abs(R - Rp), np.abs(r - Bp[0]).max(), np.abs(cols[0] - Bp[1]).max(), np.abs(cols[1] - Bp[2]).max())
        print(f"T {t}: max difference to {P} {d:.2e}")
        ok &= d < 1e-9
    return 0 if ok else 1


if __name__ == "__main__":
    kw, a = OS.args(sys.argv[1:])
    if a[0] == "selftest":
        sys.exit(selftest(kw))
    t, A, B, out = float(a[0]), a[1], a[2], a[3]
    R, r, cols = mix(t, A, B)
    with open(out, "w") as f:
        f.write("# R1 %.17g\n" % R)
        for row in zip(r, *cols):
            f.write(" ".join("%.17e" % v for v in row) + "\n")
    print(out, len(r), "R1", R)
