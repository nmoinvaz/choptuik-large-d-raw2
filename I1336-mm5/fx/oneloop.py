"""oneloop.py BINARY SYMBOL_PATTERN MULS: print the first loop with MULS `mul`s in the functions whose name has SYMBOL_PATTERN."""
import re
import subprocess
import sys

text = subprocess.run(["otool", "-tv", sys.argv[1]], capture_output=True, text=True, check=True).stdout.splitlines()
name, ins = "", []
for line in text + ["end:"]:
    p = line.split(None, 1)
    if len(p) == 2 and re.fullmatch("[0-9a-f]+", p[0]):
        ins.append((int(p[0], 16), p[1].replace("\t", " ")))
        continue
    if re.search(sys.argv[2], name):
        at = {a: i for i, (a, _) in enumerate(ins)}
        for i, (a, t) in enumerate(ins):
            m = re.match(r"(?:b\.\w+|b|cbnz \w+,|cbz \w+,)\s+0x([0-9a-f]+)", t)
            if m and int(m[1], 16) < a and int(m[1], 16) in at:
                seg = ins[at[int(m[1], 16)]:i + 1]
                if sum(s.split()[0] == "mul" for _, s in seg) == int(sys.argv[3]):
                    print(name[:80], len(seg))
                    print("\n".join(s for _, s in seg))
                    sys.exit()
    name, ins = line, []
