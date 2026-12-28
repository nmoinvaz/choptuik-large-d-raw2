"""largeM.py [--mutate]: ladder in octo-double and in Big<5> from the same stored states at M = 57; 4 threads, nice 10.

The two pass if omega and every coefficient differ by less than 1e-40.  --mutate puts Im Y_(0,1) of the big run's start off by 1e-30, the
one coefficient a solve holds (the phase), and must exit 1.  Newton removes an error in any other coefficient (--mutate=other: passes)."""
import os
import re
import subprocess
import sys
import time
from decimal import Decimal, getcontext

getcontext().prec = 120
O = "/Users/nathan/Source/out-1336"
STATES = (("s11_inf_M57", "0"), ("s9_D56_M57", "54"))
mutate = next((a.partition("=")[2] or "phase" for a in sys.argv[1:] if a.startswith("--mutate")), "")
word = {"": None, "phase": 5, "other": 4}[mutate]


def run(name, n, num, start, tag):
    out = f"{O}/largeM/{name}.{tag}"
    t = time.time()
    r = subprocess.run(["nice", "-n", "10", "gtimeout", "1500", f"{O}/bin/rust_big", start, out + ".out", n, "0", "4", "20", "1e-25"],
                       capture_output=True, text=True, env={**os.environ, "LADDER_NUM": num})
    with open(out + ".log", "w") as f:
        f.write(r.stdout + r.stderr)
    lines = r.stdout.splitlines()
    steps = [s for s in lines if s.startswith("it ")]
    over = [re.search(r"([0-9]+) eliminations over ([0-9]+) decades", s).groups() for s in steps]
    top = max((int(d) / int(c) for c, d in over if int(c)), default=0)
    print(f"{name} {tag}: exit {r.returncode}, {len(steps)} steps, {time.time() - t:.0f} s, {lines[-1]}; "
          f"mean part at an elimination 10^{top:.1f}", flush=True)
    assert r.returncode == 0, r.stdout[-500:]
    return [Decimal(x) for x in open(out + ".out").read().split()[3:]]


ok = True
for name, n in STATES:
    start = f"{O}/states/{name}.txt"
    od = f"{O}/largeM/{name}.od.out"
    a = [Decimal(x) for x in open(od).read().split()[3:]] if mutate else run(name, n, "od", start, "od")
    if mutate:
        t = open(start).read().split()
        t[word] = str(Decimal(t[word]) + Decimal("1e-30"))
        start = f"{O}/largeM/{name}.{mutate}.in"
        with open(start, "w") as f:
            f.write(" ".join(t[:3]) + "\n" + "\n".join(t[3:]) + "\n")
    b = run(name, n, "big", start, mutate or "big")
    assert len(a) == len(b)
    d = [abs(x - y) for x, y in zip(a, b)]
    most = max(d[1:])
    same = d[0] < Decimal("1e-40") and most < Decimal("1e-40")
    ok &= same
    print(f"{name} od against {mutate or 'big'}: omega differs by {float(d[0]):.1e}, the coefficients by {float(most):.1e} "
          f"(largest coefficient {float(max(map(abs, a[1:]))):.1f}); {'within' if same else 'NOT within'} 1e-40", flush=True)
print("PASS" if ok else "FAIL")
sys.exit(not ok)
