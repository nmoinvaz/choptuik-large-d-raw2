p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


sub('''1.001 if kw.get("mutate") == "radius" else 1.0)''', '''0.999 if kw.get("mutate") == "radius" else 1.0)''')
sub('''the cone's radius off by 1e-3)."""''', '''the cone's radius short by 1e-3)."""''')
sub('''    if kw.get("mutate") == "radius":
        R1 *= 1.001''', '''    if kw.get("mutate") == "radius":
        R1 *= 0.99''')
sub('''rational ones at aim_tune's margin of 1.6 end more than 0.1 before it (--mutate=radius)."""''',
    '''rational ones at aim_tune's margin of 1.6 end more than 0.1 before it (--mutate=radius: the cone's radius short by 1e-2)."""''')
sub('(("series", (1.02, 1.05, MARGIN3, 1.2, 1.4)), ("rational", (1.02, 1.05, MARGIN3, 1.2, 1.4, AT.MARGIN)))',
    '(("series", (1.02, 1.05, 1.1, 1.2, MARGIN3)), ("rational", (1.02, 1.05, 1.1, 1.2, MARGIN3, AT.MARGIN)))')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
