import re

p = 'src/kern.rs'
s = open(p).read()
a = s.index('/// x in order against every `step`th y')
b = s.index("/// the products of one pair's Cauchy sum")
s = s[:a] + s[b:]
s, n = re.subn(r'    Walk::new\(x, y,.*?\n(        \.map\(.*?\n)?\}', '''    x.iter()
        .zip(y.iter().rev())
        .map(|(x, y)| (N::factor::<S>(x), N::factor::<S>(y)))
}''', s, count=1, flags=re.S)
assert n == 1
for old, new in [('''            let products = Walk::new(&x, a, b, nb as isize)
                .map(|(x, a)| (N::single::<S>(x), N::factor::<S>(a)));''', '''            let products = x
                .iter()
                .zip(&a[b * n..][..n])
                .map(|(x, a)| (N::single::<S>(x), N::factor::<S>(a)));'''),
                 ('''        let nb = out.len();
        let x: Vec''', '''        let x: Vec'''),
                 ('/// out = sum over m < n of x(m) times column m of a, the columns out.len() blocks each, at the first `points` lanes',
                  '''/// out[b] = sum of x(m) a[b*n + m] over m < n, at the first `points` lanes. The table goes by output block, so that a sum
/// reads it straight through.'''),
                 ('    assert!(a.len() >= n * out.len());', '    assert_eq!(a.len(), n * out.len());'),
                 ('use std::marker::PhantomData;\n', '')]:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
open(p, 'w').write(s)
p = 'src/ladder.rs'
s = open(p).read()
for old, new in [('N::set(&mut modes[i * hb + col / W], col % W, narrow(scaled));', 'N::set(&mut modes[col / W * g + i], col % W, narrow(scaled));'),
                 ('N::set(&mut grid[col * nb + i / W], i % W, narrow(v));', 'N::set(&mut grid[i / W * 2 * m + col], i % W, narrow(v));'),
                 ('/// column i holds cos and -sin of mu theta_i over G, mu in the order of the projected values; odd and even mu',
                  '/// cos and -sin of mu theta_i over G at [b*G + i], lane j of it the projected value 8b + j; odd and even mu'),
                 ('/// column m holds what mode value m adds to the grid, the real part\'s mean once',
                  "/// what mode value m adds to grid block b at [b*values + m], the real part's mean once")]:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
open(p, 'w').write(s)
