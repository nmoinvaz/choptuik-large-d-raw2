#!/usr/bin/env python3
"""table.py RESIDS SVALS OUT: per state the residual, the lowest singular value of the Jacobian, their ratio and the period's part of
one more exact Newton step. RESIDS is the output of probe/resids.sh, SVALS is svals/all.txt."""
import re
import sys


def main(resids, svals, out):
    res, name = {}, None
    for line in open(resids):
        if not line.startswith(" "):
            name = line.strip().removesuffix(".rts")
        elif "max|F|" in line:
            res[name] = (float(re.search(r"max\|F\| ([0-9.e+-]+)", line)[1]), float(re.search(r"Delta ([0-9.]+)", line)[1]))
    rows = []
    for line in open(svals):
        m = re.match(r"(\S+) svals D (\S+) .*? smallest (\S+) .*? step \|F\| (\S+), \|dz\| (\S+) at .*? dDelta (\S+)", line)
        state, d, sigma, f_harm, dz, dDelta = m[1], float(m[2]), *map(lambda s: float(s.rstrip(",")), m.groups()[2:])
        f_max, period = res[state]
        rows.append((d, state, period, f_max, f_harm, sigma, f_max / sigma, f_harm / sigma, dz, dDelta))
    rows.sort(reverse=True)
    with open(out, "w") as o:
        o.write("D state period max|F| harmonic|F| sigma max|F|/sigma harm|F|/sigma step|dz| step_dDelta\n")
        for d, state, period, *x in rows:
            o.write(f"{d:g} {state} {period:.9f} " + " ".join(f"{v:.1e}" for v in x) + "\n")
    print(open(out).read(), end="")
    print(f"states {len(rows)}; with max|F|/sigma < 1e-3: {sum(r[6] < 1e-3 for r in rows)}; with harm|F|/sigma < 1e-3: "
          f"{sum(r[7] < 1e-3 for r in rows)}; largest |step_dDelta| {max(abs(r[9]) for r in rows):.1e}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
