p = 'solver/matter/near_tuned.py'
s = open(p, encoding='utf-8', newline='').read()


def swap(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


swap('''        counts = [sum(abs(p - pstar) <= 1e-3 for p in v) for v in side.values()]''',
     '''        counts = [sum(abs(p - pstar) <= STEP_AROUND for p in v) for v in side.values()]''')
swap('''        bar(min(counts) >= 8 and max(nearest) <= STEP_CLOSE,
            f"step 0.15, solution 2: {counts} runs on the two sides, the nearest of each within {max(nearest):.1e} of p*")''',
     '''        bar(min(counts) >= 8 and max(nearest) <= STEP_CLOSE,
            f"step 0.15, solution 2: {counts} runs within {STEP_AROUND:.0e} of p* on the two sides, the nearest of each "
            f"within {max(nearest):.1e}")''')
swap('''STEP_SHIFT, STEP_CLOSE, STEP_S, STEP_AT = 1e-5, 1e-8, 4.10e-4, 0.00018611''',
     '''STEP_SHIFT, STEP_CLOSE, STEP_S, STEP_AT = 1e-5, 1e-8, 4.10e-4, 0.00018611
STEP_AROUND = 1e-6      # at least 8 runs on each side within this of p*''')
open(p, 'w', encoding='utf-8', newline='').write(s)
