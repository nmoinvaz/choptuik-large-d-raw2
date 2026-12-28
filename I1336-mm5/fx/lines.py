"""lines.py SAMPLE LEAF: the samples of the functions whose name starts with LEAF, by the source line that called them."""
import collections
import re
import sys

text = open(sys.argv[1]).read()
g = text[text.index("Call graph:"):text.index("Total number in stack")].splitlines()[1:]
nodes = [(len(m[1]), int(m[2]), m[3]) for m in (re.match(r"^([ +!:|]*)(\d+) (.*)$", line) for line in g) if m]
own, stack = collections.Counter(), []
for i, (d, n, name) in enumerate(nodes):
    while stack and stack[-1][0] >= d:
        stack.pop()
    stack.append((d, name))
    kids, child = 0, None
    for dd, k, _ in nodes[i + 1:]:
        if dd <= d:
            break
        child = dd if child is None else child
        if dd == child:
            kids += k
    if n > kids and name.startswith(sys.argv[2]):
        c = stack[-2][1]
        loc = re.findall(r"(\S+\.(?:cpp|h|rs):\d+)", c)
        own[c.split("  (in ")[0][:40], loc[-1] if loc else "?"] += n - kids
for k, v in own.most_common(25):
    print(v, *k)
