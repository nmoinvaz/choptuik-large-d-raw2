"""paths.py SAMPLE: the samples of each leaf function together with the last two ladder frames that called it."""
import collections
import re
import sys


def short(s):
    for k in ("cauchy", "metric", "project", "grid", "eliminate", "newton_step", "zz", "linear", "below", "lhs", "values", "product",
              "Tables", "Conv", "Apply", "Lin", "AddTo", "Mix", "Num3sum", "column", "memmove", "dot"):
        if re.search(r"\d" + k, s) or (k in ("memmove",) and k in s):
            tail = "{closure}" if s.startswith("_RNC") else ""
            return k + tail
    return s[:30]


text = open(sys.argv[1]).read()
nodes = []
for line in text[text.index("Call graph:"):text.index("Total number in stack")].splitlines()[1:]:
    m = re.match(r"^([ +!:|]*)(\d+) (.*)$", line)
    if m:
        nodes.append((len(m[1]), int(m[2]), m[3].split("  (in ")[0]))
own, stack, total = collections.Counter(), [], 0
for i, (depth, n, name) in enumerate(nodes):
    while stack and stack[-1][0] >= depth:
        stack.pop()
    stack.append((depth, name))
    kids = 0
    for j in range(i + 1, len(nodes)):
        d, k, _ = nodes[j]
        if d <= depth:
            break
        if d == nodes[i + 1][0]:
            kids += k
    if n > kids:
        total += n - kids
        own[" < ".join(short(s) for _, s in reversed(stack[-4:]))] += n - kids
for k, v in own.most_common(16):
    print(f"{v:6d} {100 * v / total:5.1f}%  {k}")
