"""tree.py SAMPLE...: samples of each outermost solver function in a `sample` call graph, main thread and workers together."""
import collections
import re
import sys

WANT = ("eliminate", "project", "grid", "conv", "Conv", "Apply", "apply", "product", "metric", "zz", "below", "lhs", "linear", "values",
        "newton_step", "solve", "main")
for path in sys.argv[1:]:
    text = open(path).read()
    graph = text[text.index("Call graph:"):text.index("Total number in stack")]
    stack, own = [], collections.Counter()
    nodes = []
    for line in graph.splitlines()[1:]:
        m = re.match(r"^([ +!:|]*)(\d+) (.*)$", line)
        if m:
            nodes.append((len(m[1]), int(m[2]), m[3].split("  (in ")[0]))
    total = 0
    for i, (depth, n, name) in enumerate(nodes):
        while stack and stack[-1][0] >= depth:
            stack.pop()
        stack.append((depth, name))
        children = 0
        for d, k, _ in nodes[i + 1:]:
            if d <= depth:
                break
            if d == nodes[i + 1][0]:
                children += k
        rest = n - children
        if rest <= 0:
            continue
        total += rest
        label = "other"
        for _, s in reversed(stack):
            short = re.sub(r"_R[A-Za-z]*Cs[A-Za-z0-9]+_6ladder", "", s)
            hit = next((w for w in WANT if re.search(r"(?<![A-Za-z_])\d*" + w + r"(?![a-z_])", short)), None)
            if hit:
                label = hit
                break
        own[label] += rest
    print(path, "total", total)
    for k, v in own.most_common(12):
        print(f"  {k:12s} {v:7d} {100 * v / total:5.1f}%")
