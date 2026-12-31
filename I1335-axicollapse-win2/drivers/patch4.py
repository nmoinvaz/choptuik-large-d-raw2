p = 'src/cone.rs'
s = open(p, encoding='utf-8').read()
def sub(a, b, count=1):
    global s
    assert s.count(a) == count, (a, s.count(a))
    s = s.replace(a, b)

sub('let powers = [0.0, n, n - 2.0, 0.5 * n];', '// the sources of X f and X psi carry 1 / r, so they are integrated as r times the source\n        let powers = [0.0, n, n - 2.0, 0.5 * n - 1.0];')
sub('/// quadrature weights with r^a included, for a = 0, n, n - 2, n / 2', '/// quadrature weights with r^a included, for a = 0, n, n - 2, n / 2 - 1')
sub('eqs::src_f(n, &j, &ex, drop) + forced(i, 3)', 'pts.r[i / ny] * (eqs::src_f(n, &j, &ex, drop) + forced(i, 3))')
sub('eqs::src_psi(n, &j, &ex, drop) + forced(i, 4)', 'pts.r[i / ny] * (eqs::src_psi(n, &j, &ex, drop) + forced(i, 4))')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
