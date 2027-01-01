p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


a = s.index('PARTED = 1e-2')
b = s.index('def table(kw):', a)
s = s[:a] + '''PARTED = 1e-2   # a border's two ends have parted when their fields differ by this


def parting(R, E):
    """how the two ends of a border come apart: the difference of their fields at every zero both have, its factor per half period while
    the lower end is on solution 1 and the difference is between the rounding and 0.1, and the largest difference of the field at the
    center before the first of them ends.  Ends that stay one trajectory and are told apart only by how the run stops are no border
    (notes/AIM_FLOW.md)."""
    lo, hi = E["lo"], E["hi"]
    d = [float(np.abs(x - y).max()) for x, y in zip(lo["S"], hi["S"])]
    a, b = lo["record"], hi["record"]
    u = a[:, 0][a[:, 0] <= b[-1, 0]]
    rec = float(np.abs(a[: len(u), 1] - np.interp(u, b[:, 0], b[:, 1])).max())
    on = [AT.aligned(R, 1, (lo["S"][i], lo["s"][i], lo["gap"][i]))[0] < AT.NEAR for i in range(len(d))]
    ratios = [d[i] / d[i - 1] for i in range(1, len(d)) if on[i] and d[i - 1] > 1e-13 and d[i] < 0.1]
    factor = float(np.exp(np.mean(np.log(ratios)))) if ratios else np.nan
    off = max(abs(r / factor - 1) for r in ratios) if ratios else np.nan
    return dict(zeros=len(d), first=d[0] if d else np.nan, last=d[-1] if d else np.nan, factor=factor, off=off,
                fit=len(ratios), record=rec, parted=bool(max(d + [rec]) >= PARTED))


''' + s[b:]
sub('g = parting(E)', 'g = parting(R, E)')
sub('factor_per_half_period,largest_step_off,"\n          "zeros_in_factor', 'factor_on_solution1,largest_step_off,"\n          "steps_in_factor')

# the check
a = s.index('    for r in tuned:\n        v = B[r["run"]]')
b = s.index('\n    for r', a + 20) if False else None
old_start = a
old = s[a:s.index('%} off "\n            f"(bar 50%)")', a) + len('%} off "\n            f"(bar 50%)")')]
sub(old, '''    for r in tuned:
        v = B[r["run"]]
        f, off, n = float(v["factor_on_solution1"]), float(v["largest_step_off"]), int(v["steps_in_factor"])
        room = 0.02 if r["J"] == "80" else 0.15
        bar(v["parted"] == "1" and n >= 3 and abs(f / rate - 1) < room,
            f"{r['run']}: the ends part from {float(v['difference_first_zero']):.1e} to {float(v['difference_last_zero']):.1e} over "
            f"{v['zeros_both']} zeros, on solution 1 by {f:.2f} per half period over {n} steps (solution 1's mode {rate}, bar "
            f"{room:.0%}), one step at most {off:.0%} off")''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
