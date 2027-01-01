#!/usr/bin/env python3
"""The D 6 ladder runs: period at the start and reached, the printed errors, the constraint, the weak directions, and how far each
ends from the period 10.4660938122 that a second program finds. Two checks. 1: among the runs at --prior=1e-6 the SOLVED periods differ by 100 times the largest
printed error or more. 2: from one start, --prior=1e-4 prints an error 90 to 110 times larger and moves the period by less than 1e-6.
--mutate=error takes the printed errors at 1e-6 1000 times larger (check 1 must fail); --mutate=prior takes the 1e-4 runs' errors
for the 1e-6 ones (check 2 must fail)."""
import re
import sys
from pathlib import Path

W = Path(__file__).resolve().parents[1]
RIGHT = 10.4660938122
runs = [("stored, fast", "mm/run/fast/6"), ("period only, fast", "why/mu_fast"),
        ("period+fields, fast", "why/secant_fast"), ("stored, exact", "why/stored_exact"), ("period+fields, exact", "why/secant_exact"),
        ("stored, fast, prior 1e-4", "why/stored_fast_prior4"), ("period only, fast, prior 1e-4", "why/mu_fast_prior4"),
        ("period+fields, fast, prior 1e-4", "why/secant_fast_prior4")]
reached, printed, got = [], [], {}
print(f"{'start, mode':32} {'start':>14} {'reached':>14} {'off':>9} {'printed':>8} {'constraint':>10} {'weak':>4} {'lowest':>8} {'s':>5}  verdict")
for name, path in runs:
    try:
        log = open(f"{W}/{path}.log").read()
        secs = float(open(f"{W}/{path}.time").readline().split()[1])
    except (OSError, IndexError):
        print(f"{name:32} not run")
        continue
    start = float(re.search(r"start Delta (\S+)", log).group(1))
    weak = re.findall(r"jacobian \d+: (\d+) weak of sigma (\S+) up", log)
    m = re.search(r"^SOLVED \(Delta's error by the rows ([^;]+);.*Delta (\S+) M 128; constraint ([^,]+),", log, re.M)
    if not m:
        last = re.findall(r"^(NOT SOLVED.*|rtshoot.*)$", log, re.M)
        print(f"{name:32} {start:14.10f} {(last or ['no verdict'])[-1][:90]}")
        continue
    value = float(m.group(2))
    got[path] = (value, float(m.group(1)))
    if "prior4" not in path:
        reached.append(value)
        printed.append(float(m.group(1)) * (1000 if "--mutate=error" in sys.argv else 1))
    print(f"{name:32} {start:14.10f} {value:14.10f} {value - RIGHT:+9.1e} {float(m.group(1)):8.1e} {m.group(3):>10} "
          f"{weak[-1][0]:>4} {float(weak[-1][1]):8.1e} {secs:5.0f}  SOLVED")
spread = max(reached) - min(reached)
print(f"check 1: spread of the SOLVED periods at prior 1e-6 {spread:.1e}, largest printed error {max(printed):.1e}, ratio {spread / max(printed):.0f}")
bad = [] if spread >= 100 * max(printed) else ["1"]
for a, b in (("mm/run/fast/6", "why/stored_fast_prior4"), ("why/mu_fast", "why/mu_fast_prior4"), ("why/secant_fast", "why/secant_fast_prior4")):
    (va, ea), (vb, eb) = got[a], got[b]
    if "--mutate=prior" in sys.argv:
        ea = eb
    print(f"check 2: {b.split('/')[-1]}: printed error x{eb / ea:.0f}, period moved {vb - va:+.1e}")
    if not (90 <= eb / ea <= 110 and abs(vb - va) < 1e-6):
        bad.append("2")
print("FAIL: check " + ", ".join(sorted(set(bad))) if bad else "PASS")
sys.exit(bool(bad))
