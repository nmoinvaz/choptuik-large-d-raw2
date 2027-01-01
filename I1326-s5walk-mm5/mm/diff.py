#!/usr/bin/env python3
"""diff.py D: how far the two builds of cmp.sh are apart at D: the residual of the same state, its singular values and the
solved state."""
import re
import sys
from decimal import Decimal, getcontext
from pathlib import Path

sys.path.insert(0, "/Users/nathan/Source/out-s5walk")
from clean import read

getcontext().prec = 50
RUN = Path(__file__).parent / "run"
d = sys.argv[1]
f, sigma, step, period, state = {}, {}, {}, {}, {}
for b in ("fast", "exact", "rtl10"):
    sv = RUN / b / f"{d}.svals"
    if sv.exists():
        t = sv.read_text()
        f[b] = [Decimal(a) + Decimal(c) for a, c in re.findall(r"^f \d+ (\S+) (\S+)$", t, re.M)]
        sigma[b] = [Decimal(x) for x in re.search(r"^svals .* smallest (.*?) at ", t, re.M).group(1).split()]
        step[b] = re.search(r"^step .*", t, re.M).group(0)
    log = RUN / b / f"{d}.log"
    if log.exists():
        m = re.search(r"^(SOLVED|NOT SOLVED)\b.*? D \S+ Delta (\S+) ", log.read_text(), re.M)
        if m:
            period[b] = Decimal(m.group(2))
            state[b] = read(str(RUN / b / f"{d}.rts"))[1]
if "exact" in f:
    print(f"residual: max|F| {max(map(abs, f['fast'])):.3e} fast, {max(map(abs, f['exact'])):.3e} exact; "
          f"largest change of an entry {max(abs(x - y) for x, y in zip(f['fast'], f['exact'])):.3e}")
    for i, (x, y) in enumerate(zip(sigma["fast"], sigma["exact"])):
        print(f"sigma {i + 1}: {x:.6e} fast, {y:.6e} exact, change {100 * float(y / x - 1):+.2e} %")
    for b in step:
        print(b, step[b])
for b, p in period.items():
    print(f"period {b:6} {p:.26f}")
for a, b in (("fast", "exact"), ("fast", "rtl10")):
    if a in state and b in state:
        x, y = state[a], state[b]
        change = (x[:, 0] - y[:, 0]) + (x[:, 1] - y[:, 1])
        i = abs(change).argmax()
        print(f"{a} - {b}: period {period[a] - period[b]:.3e}, largest state change {abs(change[i]):.3e} at unknown {i} of {len(change)}, "
              f"same bytes {(RUN / a / f'{d}.rts').read_bytes() == (RUN / b / f'{d}.rts').read_bytes()}")
