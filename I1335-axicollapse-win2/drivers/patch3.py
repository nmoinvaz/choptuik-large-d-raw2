p = 'src/cone.rs'
s = open(p, encoding='utf-8').read()
def sub(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b, 1)

sub('const Q0: usize = 5;', '''const Q0: usize = 5;
/// fine points that give the weights of r^a on a cell near the center and on the others
const FINE: [usize; 2] = [12, 4];''')
sub('    pw0: [Vec<f64>; 4],', '''    pw0: [Vec<f64>; 4],
    /// (position, weight, the Lagrange values of the Q points) on [0, 1], for FINE[0] and FINE[1] points
    fine: [Vec<(f64, f64, [f64; Q])>; 2],''')
sub('        Cone {\n', '''        let fine = std::array::from_fn(|i| {
            let (t, w) = legendre01(FINE[i]);
            t.iter().zip(&w).map(|(&t, &w)| (t, w, lagrange::<Q>(&xg, t))).collect()
        });
        Cone {
            fine,
''')
a = s.index('                for a in 0..4 {\n                    let w = if c == 0 {')
b = s.index('        p.cell.push(p.r.len());\n    }')
s = s[:a] + '''                if c == 0 {
                    for a in 0..4 {
                        p.w[a].push(h.powf(self.powers[a] + 1.0) * self.pw0[a][q]);
                    }
                }
            }
            if c > 0 {
                // the integral over the cell of r^a times the Lagrange polynomial of each point
                let fine = &self.fine[usize::from(c >= 8)];
                for a in 0..4 {
                    let mut w = [0.0; Q];
                    if a == 0 {
                        w.iter_mut().zip(&self.wg).for_each(|(w, g)| *w = h * g);
                    } else {
                        for (x, g, l) in fine {
                            let v = h * g * (r[c] + h * x).powf(self.powers[a]);
                            (0..Q).for_each(|q| w[q] += v * l[q]);
                        }
                    }
                    p.w[a].extend_from_slice(&w);
                }
            }
        }
''' + s[b:]
open(p, 'w', encoding='utf-8', newline='\n').write(s)
