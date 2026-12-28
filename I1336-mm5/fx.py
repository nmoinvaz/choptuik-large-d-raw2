"""fx.py STATE... [--num=fixed|big] [--mutate]: the C++ fixed-point solver and ladder in LADDER_NUM=fixed from the same states.

Passes (exit 0) if every run exits 0 and the two write the same bytes.  --mutate puts Im Y_(0,1) of the Rust run's start off by 1e-30, and
must exit 1."""
import os
import subprocess
import sys
import time
from decimal import Decimal, getcontext

getcontext().prec = 120
O = "/Users/nathan/Source/out-1336"
NEW = "/Users/nathan/Worktrees/choptuik-large-d/wip-i1336-rust/solver/inner_conv/ladder/target/release/ladder"
CPP = f"{O}/bin/cpp_fx"
N = {"s3_16": "14", "s4_D12_M41_J600": "10", "s6_inf": "0", "s7_D24": "22", "s8_D100_M25_J210": "98", "s9_D56_M57": "54",
     "s11_inf_M57": "0"}
os.makedirs(f"{O}/fx", exist_ok=True)
mutate = "--mutate" in sys.argv
num = next((a.partition("=")[2] for a in sys.argv if a.startswith("--num=")), "fixed")


def run(exe, tag, name, start):
    out = f"{O}/fx/{name}.{tag}.out"
    if os.path.exists(out):
        os.remove(out)
    t = time.time()
    r = subprocess.run(["nice", "-n", "10", "gtimeout", "900", exe, start, out, N[name], "0", "2", "20", "1e-25"],
                       capture_output=True, text=True, env={**os.environ, "LADDER_NUM": num})
    with open(f"{O}/fx/{name}.{tag}.log", "w") as f:
        f.write(r.stdout + r.stderr)
    print(f"{name} {tag}: exit {r.returncode}, {time.time() - t:.2f} s, {(r.stdout.splitlines() or [r.stderr])[-1][:150]}", flush=True)
    return open(out).read() if r.returncode == 0 else None


ok = True
for name in (a for a in sys.argv[1:] if not a.startswith("--")):
    start = f"{O}/states/{name}.txt"
    a = run(CPP, "cpp", name, start)
    if mutate:
        t = open(start).read().split()
        t[5] = str(Decimal(t[5]) + Decimal("1e-30"))
        start = f"{O}/fx/{name}.mutate.in"
        with open(start, "w") as f:
            f.write(" ".join(t[:3]) + "\n" + "\n".join(t[3:]) + "\n")
    b = run(NEW, "rust" if num == "fixed" else num, name, start)
    if a is None or b is None:
        ok = False
        continue
    x, y = ([Decimal(v) for v in s.split()[3:]] for s in (a, b))
    d = [abs(p - q) for p, q in zip(x, y)]
    print(f"  {'same bytes' if a == b else 'DIFFER'}: {sum(p != q for p, q in zip(x, y))} of {len(x)} numbers, omega by "
          f"{float(d[0]):.1e}, the coefficients by {float(max(d[1:])):.1e}", flush=True)
    ok &= a == b
print("PASS" if ok else "FAIL")
sys.exit(not ok)
