"""overflow.py [--mutate] [--cpp]: starts that fixed point of 4+2 words cannot hold must move to the next size and still reach od's solution.

Adds 2^p to Re Y_(J,0) of s3_16.  Newton's equations are linear in the last power, so the first step takes the addition out again.
Each case names the size that must be used last and the check that must refuse the size before it.  --mutate adds nothing and keeps the
expectations, and must exit 1.  --cpp also runs the three C++ builds on each start and prints what they do."""
import os
import subprocess
import sys
from decimal import Decimal, getcontext

getcontext().prec = 120
O = "/Users/nathan/Source/out-1336"
EXE = "/Users/nathan/Worktrees/choptuik-large-d/wip-i1336-rust/solver/inner_conv/ladder/target/release/ladder"
N = "14"
# p, the words of each refusal in turn, the size used last, whether it solves
CASES = ((None, (), "4 fraction and 2", True), (70, ("in one row",), "4 fraction and 3", True),
         (115, ("fields reach",), "4 fraction and 3", True), (130, ("overflow", "in one row"), "6 fraction and 4", True),
         (200, ("overflow", "overflow", "in one row"), "6 fraction and 4", False))
os.makedirs(f"{O}/overflow", exist_ok=True)
mutate = "--mutate" in sys.argv


def run(exe, tag, start, num):
    out = f"{O}/overflow/{tag}.out"
    if os.path.exists(out):
        os.remove(out)
    r = subprocess.run(["nice", "-n", "10", "gtimeout", "900", exe, start, out, N, "0", "2", "20", "1e-25"],
                       capture_output=True, text=True, env={**os.environ, "LADDER_NUM": num})
    with open(f"{O}/overflow/{tag}.log", "w") as f:
        f.write(r.stdout + r.stderr)
    return r.returncode, r.stdout.splitlines(), open(out).read() if r.returncode == 0 else None


def values(text):
    return [Decimal(v) for v in text.split()[3:]]


t = open(f"{O}/states/s3_16.txt").read().split()
M, J = int(t[0]), int(t[1])
at = 4 + J * 4 * ((M + 1) // 2)  # omega is token 3
rc, _, ref = run(EXE, "od", f"{O}/states/s3_16.txt", "od")
assert rc == 0, rc
ok = True
for p, whys, size, solves in CASES:
    tag = f"p{p}m" if mutate else f"p{p}"
    start, u = f"{O}/overflow/{tag}.in", list(t)
    if p is not None and not mutate:
        u[at] = str(Decimal(u[at]) + Decimal(2) ** p)
    with open(start, "w") as f:
        f.write(" ".join(u[:3]) + "\n" + "\n".join(u[3:]) + "\n")
    rc, lines, out = run(EXE, tag, start, "fixed")
    used = [i for i, s in enumerate(lines) if s.startswith("fixed point of")]
    last = lines[used[-1]] if used else ""
    refused = [lines[i - 1] for i in used[1:]]
    if rc and len(lines) > 1:
        refused.append(lines[-2])
    good = size in last and len(refused) == len(whys) and all(w in s for w, s in zip(whys, refused))
    good &= (rc == 0) if solves else (rc == 1 and not os.path.exists(f"{O}/overflow/{tag}.out"))
    far = float(max(abs(a - b) for a, b in zip(values(out), values(ref)))) if out else None
    good &= far is not None and far < 1e-30 if solves else out is None
    print(f"2^{p}: exit {rc}, {last}; refused: {refused}; " + (f"from od by {far:.1e}" if out else "nothing written")
          + f": {'ok' if good else 'WRONG'}", flush=True)
    ok &= good
    if "--cpp" in sys.argv:
        for exe in ("cpp_fx", "cpp_fx3", "cpp_fx8"):
            r, said, c = run(f"{O}/bin/{exe}", f"{tag}.{exe}", start, "od")
            print(f"  {exe}: exit {r}, " + (("same bytes" if c == out else "DIFFERENT bytes") if c else (said or [""])[-1][:110]), flush=True)
print("PASS" if ok else "FAIL")
sys.exit(not ok)
