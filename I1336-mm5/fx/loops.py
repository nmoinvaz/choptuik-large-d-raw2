"""loops.py BINARY PATTERN: the loops with 64x64 products in the functions whose name has PATTERN: length, products, loads, stores."""
import re
import subprocess
import sys

text = subprocess.run(["otool", "-tv", sys.argv[1]], capture_output=True, text=True, check=True).stdout
funcs, name, body = [], None, []
for line in text.splitlines():
    if line.endswith(":") and not line.startswith("0"):
        funcs.append((name, body))
        name, body = line[:-1], []
    else:
        p = line.split(None, 2)
        if len(p) >= 2 and re.fullmatch("[0-9a-f]+", p[0]):
            body.append((int(p[0], 16), p[1], p[2] if len(p) > 2 else ""))
funcs.append((name, body))
for name, body in funcs:
    if not name or not re.search(sys.argv[2], name):
        continue
    at = {a: i for i, (a, _, _) in enumerate(body)}
    loops = []
    for i, (a, op, args) in enumerate(body):
        m = re.search(r"0x([0-9a-f]+)", args)
        if (op.startswith("b.") or op in ("b", "cbnz", "cbz", "tbnz", "tbz")) and m and int(m[1], 16) < a and int(m[1], 16) in at:
            seg = body[at[int(m[1], 16)]:i + 1]
            mul = sum(o == "mul" for _, o, _ in seg)
            if mul:
                ld = sum(o.startswith("ld") for _, o, _ in seg)
                st = sum(o.startswith("st") for _, o, _ in seg)
                sp = sum(o.startswith(("ld", "st")) and "[sp" in x for _, o, x in seg)
                loops.append((len(seg), mul, ld, st, sp))
    if loops:
        print(name[:90], "instructions", len(body))
        print("   (length, mul, loads, stores, stack)", loops[:24])
