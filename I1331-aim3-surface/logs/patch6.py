p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


import re
s, n = re.subn(r'MARGIN3 = 1\.1( +# how far past solution 3.s light cone the start data reaches)', r'MARGIN3 = 1.4\1', s)
assert n == 1
s, n = re.subn(r'DEG = 12 +# of the mode.s polynomial[^\n]*', "DEG = 6                                 # of the mode's polynomial: off by 8e-4 inside the cone, no larger outside it to 1.4", s)
assert n == 1
sub('''    series' own (--cone), the mode a polynomial of degree --deg (12).  At D = 12 small features beyond the cone focus into black
    holes, so the data reach only 1.1 times the cone (notes/AIM_THREE.md).  Exits 1 before the run when the start differs from
    the reference inside the cone (--mutate=radius: the cone's radius off by 1e-3)."""''', '''    series' own (--cone), the mode a polynomial of degree --deg (6).  At D = 12 small features beyond the cone focus into black
    holes: a mode continued at degree 12 makes them beyond 1.1 times the cone (notes/AIM_THREE.md).  Exits 1 before the run when
    the start differs from the reference inside the cone (--mutate=radius: the cone's radius off by 1e-3)."""''')
sub('[--margin=1.1] [--deg=12]', '[--margin=1.4] [--deg=6]')
sub('(why the start data stop at 1.1; exit 1)', "(aim_tune's start data against the series'; exit 1)")
open(p, 'w', encoding='utf-8', newline='\n').write(s)
