#!/usr/bin/env python3
"""table.py [--mutate=f|sigma|period]: the two builds of cmp.sh side by side, at each D. Fails (exit 1) when the residual of the
same state changes by 1e-28 or more, a singular value by 1 % or more, or the period reached by 1e-9 or more. A mutation
changes the exact-sum build's numbers by ten times its limit (2e-27, 10 %, 1e-8) and must fail."""
import re
import sys
from decimal import Decimal, getcontext
from pathlib import Path

getcontext().prec = 50
RUN = Path(__file__).parent / "run"
mutate = next((a.split("=")[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")


def read(build, d):
    sv = (RUN / build / f"{d}.svals").read_text()
    f = [Decimal(a) + Decimal(b) for a, b in re.findall(r"^f \d+ (\S+) (\S+)$", sv, re.M)]
    head = re.search(r"^svals .* smallest (.*?) at ", sv, re.M)
    sigma = [Decimal(x) for x in head.group(1).split()]
    log = (RUN / build / f"{d}.log").read_text()
    end = re.search(r"^(SOLVED|NOT SOLVED)\b.*? D \S+ Delta (\S+) ", log, re.M)
    secs = lambda name: float(re.search(r"^real (\S+)", (RUN / build / name).read_text(), re.M).group(1))
    resid = re.search(r"max\|F\| (\S+?);", (RUN / build / f"{d}.resid").read_text()).group(1)
    return {"f": f, "sigma": sigma, "word": end.group(1), "period": Decimal(end.group(2)), "resid": resid,
            "svals_s": secs(f"{d}.svals.time"), "solve_s": secs(f"{d}.time")}


bad = []
print("build  D     max|F| resid  max|F| harmonics        sigma_1..5                                  period reached          solve       svals s  solve s")
for d in ("6.6", "6.25", "6"):
    a, b = read("fast", d), read("exact", d)
    if mutate == "f":
        b["f"][0] += Decimal("2e-27")
    if mutate == "sigma":
        b["sigma"][0] *= Decimal("1.1")
    if mutate == "period":
        b["period"] += Decimal("1e-8")
    for name, r in (("fast", a), ("exact", b)):
        print(f"{name:6} {d:5} {r['resid']:13} {max(map(abs, r['f'])):.15e}  {' '.join(f'{s:.3e}' for s in r['sigma']):43} "
              f"{r['period']:.20f} {r['word']:11} {r['svals_s']:7.0f}  {r['solve_s']:7.0f}")
    assert len(a["f"]) == len(b["f"]) > 1000, "residual vectors missing"
    df = max(abs(x - y) for x, y in zip(a["f"], b["f"]))
    ds = max(abs(y / x - 1) for x, y in zip(a["sigma"], b["sigma"]))
    dp = abs(b["period"] - a["period"])
    print(f"       {d:5} changes: |F| entries {df:.2e} (limit 1e-28), sigma {100 * float(ds):.2e} % (limit 1 %), period {dp:.2e} "
          f"(limit 1e-9), states {'same bytes' if (RUN / 'fast' / f'{d}.rts').exists() and (RUN / 'fast' / f'{d}.rts').read_bytes() == (RUN / 'exact' / f'{d}.rts').read_bytes() else 'differ'}")
    for what, over in (("|F|", df >= Decimal("1e-28")), ("sigma", ds >= Decimal("0.01")), ("period", dp >= Decimal("1e-9"))):
        if over:
            bad.append(f"{what} at D {d}")
if (RUN / "rtl10" / "6.6.rts").exists():
    same = (RUN / "rtl10" / "6.6.rts").read_bytes() == (RUN / "fast" / "6.6.rts").read_bytes()
    print(f"control: the unchanged program's D 6.6 state is {'the same bytes as' if same else 'DIFFERENT from'} the fast build's")
    if not same:
        bad.append("the fast build is not the program in use")
print(f"FAIL: {', '.join(bad)}" if bad else "PASS: no change past the limits")
sys.exit(1 if bad else 0)
