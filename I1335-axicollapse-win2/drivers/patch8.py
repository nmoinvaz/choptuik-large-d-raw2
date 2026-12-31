p = 'src/run.rs'
s = open(p, encoding='utf-8').read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
sub('let mut dt = p.cfl * h;', '''// the nodes move at the speed of the most ingoing ray, 1 / 2 in flat space
        let fastest = aux.speed.iter().fold(0.5f64, |m, v| m.max(-v));
        let mut dt = p.cfl * h / (2.0 * fastest);''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
