//! Operand sets and each release's quotients, as little-endian f64 on stdout, one block per (operator, class):
//! a[4], b[4], then for 8.2.0, 9.0.0, 10.11.0 the scalar quotient[4] and the SIMD lane quotient[4].
//! optest N
use std::io::Write;

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9e3779b97f4a7c15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xbf58476d1ce4e5b9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94d049bb133111eb);
        z ^ (z >> 31)
    }
    fn below(&mut self, n: u64) -> u64 { self.next() % n }
    /// a signed number in [1, 2)
    fn signed(&mut self) -> f64 {
        let m = f64::from_bits(0x3ff0000000000000 | (self.next() >> 12));
        if self.next() & 1 == 0 { m } else { -m }
    }
}

/// the next part: at most half an ulp of p, 2^-gap below it
fn below_part(p: f64, m: f64, gap: i32) -> f64 {
    if p == 0.0 { return 0.0; }
    let e = ((p.abs().to_bits() >> 52) & 0x7ff) as i32 - 1023;
    (m * 0.5) * 2f64.powi(e - 53 - gap)
}

fn operand(r: &mut Rng, class: usize, which: usize) -> [f64; 4] {
    let mut x = [r.signed() * 2f64.powi(r.below(61) as i32 - 30), 0.0, 0.0, 0.0];
    let k = 1 + r.below(3) as usize;
    let pattern = r.below(3);
    for i in 1..4 {
        let mut m = r.signed();
        let mut gap = 0;
        match class {
            1 if i >= k => m = 0.0,
            2 if i == k => gap = 20 + r.below(81) as i32,
            3 => gap = r.below(121) as i32,
            4 => {
                // parts at their largest, in one sign or alternating
                let s = x[0].signum() * if pattern == 2 || (pattern == which as u64 && i % 2 == 1) { -1.0 } else { 1.0 };
                m = s * (2.0 - 2f64.powi(-(20 + r.below(32) as i32)));
            }
            _ => {}
        }
        x[i] = below_part(x[i - 1], m, gap);
    }
    x
}

macro_rules! quotients {
    ($name:ident, $dq:ident, $md:ident) => {
        fn $name(a: &[[f64; 4]], b: &[[f64; 4]], out: &mut [[[f64; 4]; 2]]) {
            use $md::qd::QD;
            use $md::native::QV;
            for c in (0..a.len()).step_by(8) {
                let load = |v: &[[f64; 4]]| {
                    let p: [[f64; 8]; 4] = std::array::from_fn(|i| std::array::from_fn(|j| v[c + j][i]));
                    QV::load([&p[0], &p[1], &p[2], &p[3]])
                };
                let q = load(a) / load(b);
                for j in 0..8 {
                    out[c + j][0] = (QD { x: a[c + j] } / QD { x: b[c + j] }).x;
                    out[c + j][1] = q.lane(j).x;
                }
            }
        }
        /// double-double: parts 0 and 1
        fn $dq(a: &[[f64; 4]], b: &[[f64; 4]], out: &mut [[[f64; 4]; 2]]) {
            use $md::dd::DD;
            use $md::native::DV;
            for c in (0..a.len()).step_by(8) {
                let load = |v: &[[f64; 4]]| {
                    let p: [[f64; 8]; 2] = std::array::from_fn(|i| std::array::from_fn(|j| v[c + j][i]));
                    DV::load(&p[0], &p[1])
                };
                let q = load(a) / load(b);
                let (mut h, mut l) = ([0.0; 8], [0.0; 8]);
                q.store(&mut h, &mut l);
                for j in 0..8 {
                    let s = DD { hi: a[c + j][0], lo: a[c + j][1] } / DD { hi: b[c + j][0], lo: b[c + j][1] };
                    out[c + j][0] = [s.hi, s.lo, 0.0, 0.0];
                    out[c + j][1] = [h[j], l[j], 0.0, 0.0];
                }
            }
        }
    };
}
quotients!(qd820, dd820, md820);
quotients!(qd900, dd900, md900);
quotients!(qd1011, dd1011, md1011);

fn main() {
    let n: usize = std::env::args().nth(1).unwrap().parse().unwrap();
    assert!(n % 8 == 0);
    let mut out = std::io::BufWriter::new(std::io::stdout().lock());
    // operators: qd/qd, qd/dd, qd/f64, dd/dd, dd/f64 (numerator parts, divisor parts)
    for (op, &(na, nb)) in [(4, 4), (4, 2), (4, 1), (2, 2), (2, 1)].iter().enumerate() {
        for class in 0..6 {
            let mut r = Rng((op * 16 + class) as u64 + 1);
            let (mut a, mut b) = (Vec::with_capacity(n), Vec::with_capacity(n));
            for _ in 0..n {
                let cl = if class == 5 { 0 } else { class };
                let mut x = operand(&mut r, cl, 0);
                let mut y = operand(&mut r, cl, 1);
                for i in nb..4 { y[i] = 0.0; }
                if class == 5 {
                    // quotient 2^k (1 +- 2^-j): a = 2^k (y + y0 2^-j), normalized by a quad-double sum
                    use md900::qd::QD;
                    let k = 2f64.powi(r.below(41) as i32 - 20);
                    let j = 1 + r.below(if na == 2 { 110 } else { 220 }) as i32;
                    let s = if r.next() & 1 == 0 { 1.0 } else { -1.0 };
                    let sum = QD { x: y } + QD { x: [s * y[0] * 2f64.powi(-j), 0.0, 0.0, 0.0] };
                    x = sum.x.map(|p| p * k);
                }
                for i in na..4 { x[i] = 0.0; }
                a.push(x);
                b.push(y);
            }
            let mut q = vec![vec![[[0.0; 4]; 2]; n]; 3];
            let fs = if op < 3 { [qd820, qd900, qd1011] } else { [dd820, dd900, dd1011] };
            for (f, o) in fs.iter().zip(q.iter_mut()) {
                f(&a, &b, o);
            }
            for s in 0..n {
                let row = a[s].iter().chain(b[s].iter()).chain(q.iter().flat_map(|v| v[s][0].iter().chain(v[s][1].iter())));
                for x in row {
                    out.write_all(&x.to_le_bytes()).unwrap();
                }
            }
        }
    }
}
