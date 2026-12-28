"""bits.py: the dd and od solves of this tree's build against the last commit's, byte for byte; exit 1 on a difference.

Names of states limit the run to them.  --mutate compares each dd run with the od run of the same state, which must differ."""
import os
import subprocess
import sys
import time

O = "/Users/nathan/Source/out-1336"
NEW = "/Users/nathan/Worktrees/choptuik-large-d/wip-i1336-rust/solver/inner_conv/ladder/target/release/ladder"
OLD = f"{O}/head/target/release/ladder"
STATES = (("s3_16", "14"), ("s7_D24", "22"), ("s6_inf", "0"))
os.makedirs(f"{O}/bits", exist_ok=True)
ok = True


def run(exe, tag, name, n, num, extra=()):
    out = f"{O}/bits/{name}.{tag}.{num}.out"
    if os.path.exists(out):
        os.remove(out)
    t = time.time()
    r = subprocess.run(["nice", "-n", "10", "gtimeout", "900", exe, f"{O}/states/{name}.txt", out, n, "0", "4", "20", "1e-12", *extra],
                       capture_output=True, text=True, env={**os.environ, "LADDER_NUM": num})
    assert r.returncode == 0, (r.returncode, r.stdout[-500:], r.stderr[-500:])
    print(f"{name} {tag} {num}{' f64' if extra else ''}: {time.time() - t:.1f} s", flush=True)
    return open(out, "rb").read()


only = [a for a in sys.argv[1:] if not a.startswith("--")]
for name, n in (s for s in STATES if not only or s[0] in only):
    for num, extra in (("dd", ()), ("od", ()), ("dd", ("1",))):
        b = run(NEW, "new" + "".join(extra), name, n, num, extra)
        if "--mutate" in sys.argv:
            a = run(OLD, "old" + "".join(extra), name, n, "od" if num == "dd" else "dd")
        else:
            a = run(OLD, "old" + "".join(extra), name, n, num, extra)
        print(f"  {'same bytes' if a == b else 'DIFFER'}", flush=True)
        ok &= a == b
print("PASS" if ok else "FAIL")
sys.exit(not ok)
