p = 'plot_aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


sub('''one panel per start, the distance of every zero's state to solutions 1, 2 and 3 on the lower end of its border.  --check''',
    '''one panel per start, the distance of every zero's state to solutions 1, 2 and 3 on the lower end of its border, and a last panel for
the run with a second tuned number that passes solution 2 closest.  --check''')
sub('''def draw(drop=False):''', '''def closest(runs, zeros):
    """the float64 run with a second number (a small share of mode 2) that comes closest to solution 2 before it reaches solution 1"""
    def pass_(run):
        best = float("inf")
        for r in zeros:
            if r["run"] != run["run"] or r["end"] != "lo":
                continue
            if float(r["dist_solution1"]) < NEAR:
                break
            if r["dist_solution2"] != "nan":
                best = min(best, float(r["dist_solution2"]))
        return best
    return min((r for r in runs if r["sol"] == "3" and r["dd"] == "0" and r["mode"] == "2" and r["J"] == "60" and float(r["margin"]) == 1.4
                and not r["aim"] and r["zeros_shared"] and 0 < abs(float(r["eps"])) < 1e-3), key=pass_)


def draw(drop=False):''')
sub('''    picked = chosen(runs)
    nmax''', '''    picked = chosen(runs) + [closest(runs, zeros)]
    nmax''')
sub('''        svg.text(90, y + 4, label(run), size=12, fill=G.INK)''', '''        title = label(run) + ("" if run["dd"] == "1" else ", float64: both numbers tuned to pass solution 2")
        svg.text(90, y + 4, title, size=12, fill=G.INK)''')
sub('''double-double, C .45, margin 1.4",''', '''double-double (last panel float64), C .45, margin 1.4",''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
