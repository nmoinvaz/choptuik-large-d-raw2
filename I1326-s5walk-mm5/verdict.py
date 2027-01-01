#!/usr/bin/env python3
"""verdict.py [--mutate=known] NAME...: what each Newton run newt/NAME.log did. NAME is PART_HARM, PART the start (a1 a2 at D 6.25,
b1 b2 at D 5.45, c1 c2 at D 6, d1 d2 at D 6.6). A run at D 6.25 or 6.6 must end within 1e-6 of the known period, or the script exits 1 with a FAIL line;
--mutate=known moves the known period by 1e-3 and must fail."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KNOWN = {"a": 9.8186308576636, "d": 9.0317519486929, "e": 6.884854642214, "g": 8.2782861853}  # D 6.25, 6.6, 8 and 7


def read(name):
    text = open(f"{HERE}/newt/{name}.log").read()
    newton = re.search(r"Newton \|F\| (.*?); \|dz\| (.*?); scale .*?; (.*?); (\d+) unknowns, (\S+) s", text)
    end = re.search(r"^(SOLVED|NOT SOLVED)\b.*? D (\S+) Delta (\S+) .*?constraint (\S+?),", text, re.M)
    if not newton or not end:
        return None
    fnorm = newton[1].split()
    return dict(word=end[1], d=end[2], delta=float(end[3]), constraint=end[4], fnorm=fnorm, dz=newton[2].split(), stop=newton[3],
                unknowns=newton[4], seconds=float(newton[5]))


def main(args):
    shift = 1e-3 if "--mutate=known" in args else 0.0
    failed = False
    for name in (a for a in args if not a.startswith("--")):
        r = read(name)
        if r is None:
            print(f"FAIL {name}: no result in newt/{name}.log")
            failed = True
            continue
        print(f"{name}: D {r['d']} period {r['delta']:.13f} {r['stop']}; |F| {' '.join(r['fnorm'])}; |dz| {' '.join(r['dz']) or '-'}; "
              f"constraint {r['constraint']}; {r['seconds']:.0f} s")
        if name[0] in KNOWN:
            miss = r["delta"] - KNOWN[name[0]] - shift
            # a refused start keeps its period, so the residual has to fall as well
            good = abs(miss) < 1e-6 and float(r["fnorm"][-1]) < 1e-3 * float(r["fnorm"][0])
            print(f"{'PASS' if good else 'FAIL'} {name}: period minus known {miss:+.2e}, |F| {r['fnorm'][0]} -> {r['fnorm'][-1]}")
            failed |= not good
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
