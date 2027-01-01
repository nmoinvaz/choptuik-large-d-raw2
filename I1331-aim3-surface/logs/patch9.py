p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


sub('''    bar(n >= 5, f"margins compared on {n} starts (bar: 5)")''', '''    bar(n >= 5, f"margins compared on {n} starts (bar: 5)")
    # the known case: AIM_TUNE's start from solution 2, its p* made again here
    with open(os.path.join(data, "aim_tune_runs.csv"), encoding="utf-8") as h:
        note = float(next(v for v in csv.DictReader(h) if v["run"] == "s2_m2_e1e-3_J80")["p_lo"]) * (1.0001 if mutate == "known" else 1)
    for name, limit, what in (("s2_m2_e1e-3_J80", 2e-5, "from data rebuilt here"), ("s2_m2_e1e-3_storedF0_f64_m1.6", 1e-6, "from the stored data, float64")):
        v = next((v for v in runs if v["run"] == name), None)
        bar(v is not None and abs(float(v["p_lo"]) / note - 1) < limit,
            f"known case {what}: p* {float(v['p_lo']) if v else np.nan:.9e}, AIM_TUNE's {note:.9e}, off {abs(float(v['p_lo']) / note - 1) if v else np.nan:.1e} "
            f"(bar {limit:.0e})")''')
sub("by 1 %.\"\"\"", "by 1 %; --mutate=known moves AIM_TUNE's p* by 1e-4.\"\"\"")
sub('[--mutate=swap|aim|rate|margin]', '[--mutate=swap|aim|rate|margin|known]')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
