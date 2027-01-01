p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


sub('''def table(kw):''', '''PARTED = 1e-2   # a border's two ends have parted when their fields differ by this


def parting(E):
    """how the two ends of a border come apart: the difference of their states at every zero both have, its factor per half period
    over the last values under PARTED, and the largest difference of the field at the center before the first of them ends.  Ends
    that stay one trajectory and are told apart only by how the run stops are no border (notes/AIM_FLOW.md)."""
    lo, hi = E["lo"], E["hi"]
    d = [float(np.abs(a - b).max()) for a, b in zip(lo["S"], hi["S"])]
    a, b = lo["record"], hi["record"]
    u = a[:, 0][a[:, 0] <= b[-1, 0]]
    rec = float(np.abs(a[: len(u), 1] - np.interp(u, b[:, 0], b[:, 1])).max())
    # the values under PARTED, above the rounding of one zero
    use = [v for v in d if 1e-15 < v < PARTED][-8:]
    factor, off = AT.rate(use) if len(use) >= 3 else (np.nan, np.nan)
    return dict(zeros=len(d), first=d[0] if d else np.nan, last=d[-1] if d else np.nan, factor=factor, off=off / factor,
                fit=len(use), record=rec, parted=bool(max(d + [rec]) >= PARTED))


def table(kw):''')
sub('''    ru = ["run,sol,mode,eps,J,dd,cut,margin,aim,p_lo,p_hi,why_lo,why_hi,mu_max_lo,mu_max_hi,zeros_lo,zeros_hi,zeros_shared,seconds"]
''', '''    ru = ["run,sol,mode,eps,J,dd,cut,margin,aim,p_lo,p_hi,why_lo,why_hi,mu_max_lo,mu_max_hi,zeros_lo,zeros_hi,zeros_shared,seconds"]
    bo = ["run,why_lo,why_hi,zeros_both,difference_first_zero,difference_last_zero,factor_per_half_period,largest_step_off,"
          "zeros_in_factor,difference_of_center_field,parted"]
''')
sub('''            # the end point from the run itself, as in aim_tune.table''', '''            g = parting(E)
            bo.append(f"{rid},{E['lo']['why']},{E['hi']['why']},{g['zeros']},{g['first']:.3e},{g['last']:.3e},{g['factor']:.4g},"
                      f"{g['off']:.3f},{g['fit']},{g['record']:.3e},{int(g['parted'])}")
            # the end point from the run itself, as in aim_tune.table''')
sub('("runs", ru), ("zeros", zr), ("refs", rf)', '("runs", ru), ("zeros", zr), ("borders", bo), ("refs", rf)')
sub('''        writes aim_three_runs.csv, aim_three_zeros.csv and aim_three_refs.csv''',
    '''        writes aim_three_runs.csv, aim_three_zeros.csv, aim_three_borders.csv and aim_three_refs.csv''')

# check: only borders whose ends part are judged, and the count of starts
sub('''    P = paths(tuned, zeros)
    bar(len(tuned) >= 5, f"{len(tuned)} runs (bar: 5)")''', '''    B = {v["run"]: v for v in read_rows(data, "borders")}
    for r in [r for r in tuned if B[r["run"]]["parted"] != "1"]:
        print(f"      {r['run']}: no border shown: the ends differ by {float(B[r['run']]['difference_last_zero']):.1e} at their last zero "
              f"and {float(B[r['run']]['difference_of_center_field']):.1e} at the center ({r['why_lo']} and {r['why_hi']}); not judged")
    if mutate != "border":
        tuned = [r for r in tuned if B[r["run"]]["parted"] == "1"]
    P = paths(tuned, zeros)
    bar(len(tuned) >= 5, f"{len(tuned)} double-double runs with a border (bar: 5)")
    for r in tuned:
        v = B[r["run"]]
        f, off = float(v["factor_per_half_period"]), float(v["largest_step_off"])
        bar(v["parted"] == "1" and off < 0.5, f"{r['run']}: the ends part from {float(v['difference_first_zero']):.1e} to "
            f"{float(v['difference_last_zero']):.1e} over {v['zeros_both']} zeros, {f:.1f} per half period, one step at most {off:.0%} off "
            f"(bar 50%)")''')
sub('''    # a second tuned number''', '''    # every start, and the borders that are none
    mine = [r for r in runs if r["sol"] == "3"]
    starts = {(r["mode"] if float(r["eps"]) else "0", float(r["eps"])) for r in mine}
    none = [r["run"] for r in mine if r["run"] not in B]
    flat = [r["run"] for r in mine if r["run"] in B and B[r["run"]]["parted"] != "1"]
    print(f"      {len(starts)} starts from solution 3 in {len(mine)} border searches: {len(mine) - len(none) - len(flat)} borders whose ends "
          f"part, {len(flat)} whose ends do not ({' '.join(flat)}), {len(none)} searches with no change of side ({' '.join(none)})")
    # a second tuned number''')
sub("the second number's small values out.\"\"\"", "the second number's small values out; --mutate=border judges\\n    the runs whose ends never part as well.\"\"\"")
sub('[--mutate=swap|aim|rate|margin|known|second]', '[--mutate=swap|aim|rate|margin|known|second|border]')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
