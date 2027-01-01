p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


sub('''    # the known case: AIM_TUNE's start''', '''    # a second tuned number: the share of mode 2, with p bisected at each (float64, J 60)
    scan = [r for r in near if r["dd"] == "0" and float(r["margin"]) == MARGIN3 and not r["aim"] and r["mode"] == "2" and r["J"] == "60"
            and not (mutate == "second" and abs(float(r["eps"])) < 1e-4)]
    closest = sorted((float(r["eps"]), p["d2"][0], p["d2"][1]) for r, p in zip(scan, paths(scan, zeros).values()))
    for eps, d, at in closest:
        print(f"      eps {eps:+.2e} of mode 2: closest to solution 2 before solution 1 {d:.3f} at zero {at}")
    best = min(closest, key=lambda v: v[1] if np.isfinite(v[1]) else 9, default=(0, 9, 0))
    bar(best[1] < AT.NEAR, f"with a second tuned number the closest pass to solution 2 is {best[1]:.3f}, at eps {best[0]:+.2e} (bar: under {AT.NEAR})")
    # the known case: AIM_TUNE's start''')
sub("--mutate=known moves AIM_TUNE's p* by 1e-4.\"\"\"", "--mutate=known moves AIM_TUNE's p* by 1e-4; --mutate=second leaves\n    the second number's small values out.\"\"\"")
sub('[--mutate=swap|aim|rate|margin|known]', '[--mutate=swap|aim|rate|margin|known|second]')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
