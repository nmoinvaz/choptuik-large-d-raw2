"""prof_summary.py: where the samples of prof/{big,cpp}.sample are, idle threads left out"""
import collections
import re

O = "/Users/nathan/Source/out-1336/prof"
idle = ("semaphore_wait_trap", "thread_start", "__ulock_wait", "mach_absolute_time")
for tag in ("big", "cpp"):
    graph, top = open(f"{O}/{tag}.sample").read().split("Sort by top of stack")
    counts = [(int(m[2]), m[1]) for m in re.finditer(r"^\s+(.*?)\s+\(in \S+\)\s+(\d+)$", top.split("Binary Images")[0], re.M)]
    busy = sum(c for c, n in counts if n not in idle)
    print(f"{tag}: {busy} busy samples")
    for c, n in [x for x in counts if x[1] not in idle][:4]:
        name = next((s for s in ("add_prod", "_platform_memmove", "eliminate", "finish", "dot(Fx", "__ulock_wait", "__udivmodti4", "muli") if s in n), n[:60])
        print(f"    {100 * c / busy:5.1f}%  {name}")
    stack, lines, callers = [], collections.Counter(), collections.Counter()
    for row in graph.splitlines():
        m = re.match(r"^([ +!:|]*)(\d+) (.*)", row)
        if not m:
            continue
        depth, n, rest = len(m[1]), int(m[2]), m[3]
        while stack and stack[-1][0] >= depth:
            stack.pop()
        where = re.search(r"(\S+:\d+)$", rest)
        if "E8add_prod" in rest.split("  (in")[0] and where:
            lines[where[1]] += n
        if rest.startswith("_platform_memmove") and stack:
            callers[stack[-1][1]] += n
        stack.append((depth, where[1] if where else rest[:60]))
    for title, c in (("add_prod by source line", lines), ("memmove by caller", callers)):
        if c:
            print(f"    {title}: " + ", ".join(f"{k} {100 * v / sum(c.values()):.0f}%" for k, v in c.most_common(4)))
