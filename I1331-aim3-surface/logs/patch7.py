p = 'plot_aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


a = s.index("def label(run):")
b = s.index("def draw(drop=False):")
s = s[:a] + '''def label(run):
    mode, eps = float(run["mode"]), float(run["eps"])
    where = "on solution 3" if eps == 0 else f"on solution 3 {'plus' if eps > 0 else 'minus'} {abs(eps):g} of its mode {mode:.0f}"
    return f"Start {where}: p* = {float(run['p_lo']):.4g}, J = {run['J']}"


def chosen(runs):
    """the double-double runs from solution 3 at the margin of 1.4, each start on its finest grid"""
    best = {}
    for r in runs:
        if r["sol"] != "3" or r["dd"] != "1" or float(r["margin"]) != 1.4 or r["aim"] or not r["zeros_shared"]:
            continue
        key = (float(r["eps"]) != 0, int(r["mode"]) if float(r["eps"]) else 0, -float(r["eps"]))
        if key not in best or int(r["J"]) > int(best[key]["J"]):
            best[key] = r
    return [best[k] for k in sorted(best)]


''' + s[b:]
open(p, 'w', encoding='utf-8', newline='\n').write(s)
