p = 'src/cone.rs'
s = open(p, encoding='utf-8').read()

a = s.index('    fn set_points(&mut self, r: &[f64]) {')
b = s.index('    /// Solves the cone of the state and returns the rates.')
s = s[:a] + '''    fn set_points(&mut self, r: &[f64]) {
        let m = r.len();
        let p = &mut self.work.pts;
        p.centered = self.centered;
        // some degree of the basis is above the centered ones
        let causal = 2 * self.basis.s.len.saturating_sub(1) > self.centered;
        let np = Q0 + Q * (m - 2);
        p.r.clear();
        p.start.clear();
        p.lag.clear();
        p.inner.clear();
        p.cell.clear();
        for w in p.w.iter_mut() {
            w.clear();
        }
        p.r.reserve(np);
        let mut wide = Stencil::<ST>::default();
        for c in 0..m - 1 {
            let h = r[c + 1] - r[c];
            let s = c.saturating_sub(2).min(m - ST);
            if c == 0 || s != wide.first {
                wide = Stencil::new(r, s);
            }
            p.cell.push(p.r.len());
            let count = if c == 0 { Q0 } else { Q };
            let len = CAUSAL.min(c + 2);
            let first = c + 2 - len;
            let short = (causal && len == CAUSAL).then(|| Stencil::<CAUSAL>::new(r, first));
            for q in 0..count {
                let t = if c == 0 {
                    r[0] + h * self.x0[q]
                } else {
                    r[c] + h * self.xg[q]
                };
                p.r.push(t);
                p.start.push(s);
                p.lag.push(wide.at(t));
                if causal {
                    let mut l = [0.0; CAUSAL];
                    match (&short, len) {
                        (Some(st), _) => l = st.at(t),
                        (None, 2) => l[..2].copy_from_slice(&lagrange::<2>(&r[first..first + 2], t)),
                        (None, _) => l[..3].copy_from_slice(&lagrange::<3>(&r[first..first + 3], t)),
                    }
                    p.inner.push((first, len, l));
                }
                if c == 0 {
                    for a in 0..4 {
                        p.w[a].push(h.powf(self.powers[a] + 1.0) * self.pw0[a][q]);
                    }
                }
            }
            if c > 0 {
                // the integral over the cell of r^a times the Lagrange polynomial of each point
                for a in 0..4 {
                    let power = self.powers[a];
                    let mut w = [0.0; Q];
                    if power == 0.0 {
                        w.iter_mut().zip(&self.wg).for_each(|(w, g)| *w = h * g);
                    } else if power == 1.0 || power == 2.0 || c >= FAR {
                        // Gauss points are exact for these, and far from the center the power is smooth on a cell
                        for q in 0..Q {
                            let t = p.r[p.r.len() - Q + q];
                            let v = if power == 2.0 { t * t } else { t.powf(power) };
                            w[q] = h * self.wg[q] * v;
                        }
                    } else {
                        for (x, g, l) in &self.fine[usize::from(c >= 8)] {
                            let v = h * g * (r[c] + h * x).powf(power);
                            (0..Q).for_each(|q| w[q] += v * l[q]);
                        }
                    }
                    p.w[a].extend_from_slice(&w);
                }
            }
        }
        p.cell.push(p.r.len());
    }

''' + s[b:]

a = s.index('/// weights d_j with f\'(x_i)')
s = s[:a] + '''/// Lagrange weights on K nodes from `first`, with the denominators formed once for all the points that use them.
#[derive(Clone, Copy)]
struct Stencil<const K: usize> {
    first: usize,
    x: [f64; K],
    scale: [f64; K],
}

impl<const K: usize> Default for Stencil<K> {
    fn default() -> Self {
        Stencil {
            first: 0,
            x: [0.0; K],
            scale: [0.0; K],
        }
    }
}

impl<const K: usize> Stencil<K> {
    fn new(r: &[f64], first: usize) -> Self {
        let x: [f64; K] = std::array::from_fn(|j| r[first + j]);
        let scale = std::array::from_fn(|j| {
            1.0 / (0..K)
                .filter(|&m| m != j)
                .map(|m| x[j] - x[m])
                .product::<f64>()
        });
        Stencil { first, x, scale }
    }

    #[inline]
    fn at(&self, t: f64) -> [f64; K] {
        let mut w = self.scale;
        let mut p = 1.0;
        for j in 0..K {
            w[j] *= p;
            p *= t - self.x[j];
        }
        let mut p = 1.0;
        for j in (0..K).rev() {
            w[j] *= p;
            p *= t - self.x[j];
        }
        w
    }
}

''' + s[a:]

def sub(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)

sub('const FINE: [usize; 2] = [12, 4];', '''const FINE: [usize; 2] = [12, 4];
/// from this cell on, r^a at the Gauss points is as good as the product weights
const FAR: usize = 32;''')
# the causal columns are only read when a degree needs them
sub('''            let (s, len, l) = &self.inner[q];
            for j in 0..*len {
                for k in wide..nm {
                    out[q * nm + k] += l[j] * nodes[(s + j) * nm + k];
                }
            }''', '''            if wide < nm {
                let (s, len, l) = &self.inner[q];
                for j in 0..*len {
                    for k in wide..nm {
                        out[q * nm + k] += l[j] * nodes[(s + j) * nm + k];
                    }
                }
            }''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
