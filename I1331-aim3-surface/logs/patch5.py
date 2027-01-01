p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


sub('MARGIN3 = 1.2                           # how far past solution 3\'s light cone the start data reaches',
    'MARGIN3 = 1.1                           # how far past solution 3\'s light cone the start data reaches')
sub("# of the mode's polynomial: off by 1e-5 inside the cone, no larger outside it to 1.2", "# of the mode's polynomial: off by 1e-5 inside the cone, no larger outside it to 1.1")
sub('''    """aim_tune.border with solution 3's start made from the series: the state inside the past light cone and beyond it is the
    series' own (--cone), the mode a polynomial of degree --deg (12).  aim_tune.start's rational continuation of the state is off
    by 1e-3 at 1.4 times the cone, and with its margin of 1.6 the data collapse outside the cone (notes/AIM_THREE.md).  Exits 1
    before the run when the start differs from the reference inside the cone (--mutate=radius: the cone's radius off by 1e-3)."""''',
    '''    """aim_tune.border with solution 3's start made from the series: the state inside the past light cone and beyond it is the
    series' own (--cone), the mode a polynomial of degree --deg (12).  At D = 12 small features beyond the cone focus into black
    holes, so the data reach only 1.1 times the cone (notes/AIM_THREE.md).  Exits 1 before the run when the start differs from
    the reference inside the cone (--mutate=radius: the cone's radius off by 1e-3)."""''')
sub('[--margin=1.2] [--deg=12]', '[--margin=1.1] [--deg=12]')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
