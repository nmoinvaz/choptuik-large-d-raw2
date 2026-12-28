"""split.py: the samples of sample.{cpp,rust}.empty.txt by part of the solve."""
import collections
import re

CPP_LINES = {"459": "elimination", "105": "Cauchy sums", "107": "Cauchy sums", "121": "Cauchy sums", "161": "Cauchy sums",
             "163": "Cauchy sums", "53": "transforms and linear", "54": "transforms and linear",
             "61": "transforms and linear", "506": "transforms and linear"}


def leaves(path):
    g = open(path).read()
    g = g[g.index("Call graph:"):g.index("Total number in stack")].splitlines()[1:]
    nodes = [(len(m[1]), int(m[2]), m[3]) for m in (re.match(r"^([ +!:|]*)(\d+) (.*)$", x) for x in g) if m]
    stack = []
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
        if n > kids:
            yield n - kids, [s.split("  (in ")[0] + " " + " ".join(re.findall(r"\S+:\d+", s)) for _, s in stack]


def part(lang, chain):
    if lang == "cpp":
        lines = [m[1] for s in chain for m in [re.search(r"ladder_core\.h:(\d+)", s)] if m]
        if chain[-1].startswith("dot"):
            return CPP_LINES.get(lines[-1] if lines else "", "rest")
        return "elimination" if "eliminate" in chain[-1] else "rest"
    top = chain[-3:]
    if any(re.search(r"\dMix|\deliminate|memmove", s) for s in top):
        return "elimination"
    if any(re.search(r"\dcauchy|\dConv", s) for s in top):
        return "Cauchy sums"
    if any(re.search(r"\dgrid|\dproject|\dApply|\dLin", s) for s in top):
        return "transforms and linear"
    return "rest"


c = {}
for lang in ("cpp", "rust"):
    c[lang] = collections.Counter()
    for n, chain in leaves(f"sample.{lang}.empty.txt"):
        c[lang][part(lang, chain)] += n
for k in [*sorted(set(c["cpp"]) | set(c["rust"])), "all"]:
    a, b = (sum(c[x].values()) if k == "all" else c[x][k] for x in ("cpp", "rust"))
    print(f"{k:24s} {a:6d} {b:6d} {100 * (b - a) / a:+6.1f}%")
