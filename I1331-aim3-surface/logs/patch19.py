p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


sub('''    # every start, and the borders that are none
''', '''    # every border that parts: its difference grows at each zero until it reaches the threshold
    shrunk, parted = [], [k for k, v in B.items() if v["parted"] == "1"]
    for k in parted:
        d = [float(v["lo_hi_difference"]) for v in zeros if v["run"] == k and v["end"] == "lo" and v["lo_hi_difference"] != "nan"]
        if mutate == "grow" and len(d) > 4:
            d[3], d[4] = d[4], d[3]
        stop = next((i for i, v in enumerate(d) if v >= PARTED), len(d))
        if any(d[i] <= d[i - 1] for i in range(1, min(stop + 1, len(d))) if d[i - 1] > 1e-13):
            shrunk.append(k)
    bar(len(parted) >= 20 and not shrunk,
        f"{len(parted)} borders whose ends part: the difference grows at every zero until it reaches {PARTED:g} in all but {len(shrunk)}")
    # every start, and the borders that are none
''')
sub('the runs whose ends never part as well."""', 'the runs whose ends never part as well;\\n    --mutate=grow exchanges the differences of the fourth and fifth zero."""')
sub('[--mutate=swap|aim|rate|margin|known|second|border]', '[--mutate=swap|aim|rate|margin|known|second|border|grow]')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
