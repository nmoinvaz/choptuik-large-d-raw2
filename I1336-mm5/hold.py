"""hold.py [--mutate]: the held solves (hold = 1) of the C++ fixed-point solver and of ladder with LADDER_NUM unset, plain and with
LADDER_NOISE, from solution 3 at D 16.

Passes (exit 0) if the two exit alike, print the same lines (the times left out) and write the same bytes.  --mutate gives the Rust
run a noise of 1.01 times the C++'s, and must exit 1."""
import os
import re
import subprocess
import sys

O = "/Users/nathan/Source/out-1336"
NEW = "/Users/nathan/Worktrees/choptuik-large-d/wip-i1336-rust/solver/inner_conv/ladder/target/release/ladder"
os.makedirs(f"{O}/hold", exist_ok=True)
mutate = "--mutate" in sys.argv
env = {k: v for k, v in os.environ.items() if not k.startswith("LADDER_")}


def run(exe, tag, noise):
    out = f"{O}/hold/{tag}.out"
    if os.path.exists(out):
        os.remove(out)
    r = subprocess.run(["nice", "-n", "10", "gtimeout", "900", exe, f"{O}/states/s3_16.txt", out, "14", "1", "2", "6", "1e-25"],
                       capture_output=True, text=True, env={**env, **({"LADDER_NOISE": noise} if noise else {})})
    with open(f"{O}/hold/{tag}.log", "w") as f:
        f.write(r.stdout + r.stderr)
    said = [re.sub(r"[0-9.]+ ?s\b", "_ s", x) for x in r.stdout.splitlines() if not x.startswith("fixed point of")]
    return r.returncode, said, open(out, "rb").read() if os.path.exists(out) else None


ok = True
for tag, noise in (("plain", ""), ("noise", "1e-40")):
    a = run(f"{O}/bin/cpp_fx", f"{tag}.cpp", noise)
    b = run(NEW, f"{tag}.rust", "1.01e-40" if mutate and noise else noise)
    same = [p == q for p, q in zip(a, b)]
    print(f"{tag}: exit C++ {a[0]} Rust {b[0]}, lines {len(a[1])} and {len(b[1])} {'same' if same[1] else 'DIFFER'}, "
          f"state {'none' if a[2] is None else len(a[2])} bytes {'same' if same[2] else 'DIFFER'}; last: {b[1][-1][:120] if b[1] else ''}")
    ok &= all(same)
print("PASS" if ok else "FAIL")
sys.exit(not ok)
