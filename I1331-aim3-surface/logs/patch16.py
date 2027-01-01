p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


sub('''--mutate=known moves AIM_TUNE's p* by 1e-4; --mutate=second leaves
    the second number's small values out; --mutate=border judges\\n    the runs whose ends never part as well."""''',
    '''--mutate=known moves AIM_TUNE's p* by 1e-4; --mutate=second leaves
    the second number's small values out; --mutate=border judges the runs whose ends never part as well."""''')
sub('''    B = {v["run"]: v for v in read_rows(data, "borders")}
''', '''    B = {v["run"]: v for v in read_rows(data, "borders")}
    # solution 1's growing mode, per half period
    grow = float(np.exp(AT.RT_RATES[1][0] * (1.02 if mutate == "rate" else 1) * AT.DELTA[1] / 2))
''')
sub('''    grow = float(np.exp(AT.RT_RATES[1][0] * (1.02 if mutate == "rate" else 1) * AT.DELTA[1] / 2))
    measured = 0''', '''    measured = 0''')
sub('abs(f / rate - 1) < room', 'abs(f / grow - 1) < room')
sub("""(solution 1's mode {rate}, bar "
            f"{room:.0%}), one step""", """(solution 1's mode {grow:.2f}, bar "
            f"{room:.0%}), one step""")
open(p, 'w', encoding='utf-8', newline='\n').write(s)
