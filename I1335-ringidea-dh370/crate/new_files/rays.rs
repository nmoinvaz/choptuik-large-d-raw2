//! Private copy for the ring-threshold task: null rays on the stored cone slices, and the held-still ring indicator.
//! Metric ds^2 = -g e^{-2 d} du^2 - 2 e^{-d} du dr + r^2 dOmega_n. Hamiltonian H = -e^d p_u p_r + g p_r^2 / 2 + L^2 / (2 r^2),
//! state (u, r, p_r, angle) with p_r < 0 and the null constraint solved for p_u (never singular for L != 0).
//! float64 only.

pub struct Slice {
    pub u: f64,
    pub r: Vec<f64>,
    pub g: Vec<f64>,
    pub phir: Vec<f64>,
    pub delta: Vec<f64>,
}

fn lag4(x: &[f64], t: f64) -> [f64; 4] {
    let mut w = [1.0; 4];
    for j in 0..4 {
        for m in 0..4 {
            if m != j {
                w[j] *= (t - x[m]) / (x[j] - x[m]);
            }
        }
    }
    w
}

impl Slice {
    /// g, f_r and d at radius r by 4-point Lagrange interpolation
    pub fn at(&self, r: f64) -> (f64, f64, f64) {
        let m = self.r.len();
        let k = self.r.partition_point(|&x| x <= r).max(2).min(m - 2);
        let s = k - 2;
        let w = lag4(&self.r[s..s + 4], r);
        let mut o = (0.0, 0.0, 0.0);
        for j in 0..4 {
            o.0 += w[j] * self.g[s + j];
            o.1 += w[j] * self.phir[s + j];
            o.2 += w[j] * self.delta[s + j];
        }
        o
    }
}

pub struct Ray {
    pub u: f64,
    pub r: f64,
    pub p: f64,
    pub ang: f64,
    pub l: f64,
    pub rexit: f64,
    pub group: usize,
    pub done: bool,
    pub edge: bool,
    pub steps: usize,
}

struct Pair<'a> {
    a: &'a Slice,
    b: &'a Slice,
    n: f64,
}

impl<'a> Pair<'a> {
    fn fields(&self, u: f64, r: f64) -> (f64, f64, f64) {
        let th = ((u - self.a.u) / (self.b.u - self.a.u)).clamp(0.0, 1.0);
        let (g0, f0, d0) = self.a.at(r);
        let (g1, f1, d1) = self.b.at(r);
        let g = g0 + th * (g1 - g0);
        let f = f0 + th * (f1 - f0);
        let d = d0 + th * (d1 - d0);
        (g, f, d)
    }

    /// d/dlambda of (u, r, p, angle)
    fn rhs(&self, l: f64, y: &[f64; 4]) -> [f64; 4] {
        let (u, r, p) = (y[0], y[1], y[2]);
        let (g, f, d) = self.fields(u, r);
        let dr = -2.0 * r * f * f;
        let gr = (self.n - 1.0) * (1.0 - g) / r - 2.0 * r * g * f * f;
        let l2 = l * l / (r * r);
        [-d.exp() * p, (g * p * p - l2) / (2.0 * p), dr * (g * p * p + l2) / 2.0 - 0.5 * gr * p * p + l2 / r, l / (r * r)]
    }
}

/// Moves every live ray from its u to b.u through the slices a and b (fields blended linearly in u).
/// A ray ends when it passes its exit radius going out, or leaves the slice's last node.
pub fn advance(rays: &mut [Ray], a: &Slice, b: &Slice, n: f64, cstep: f64) {
    let pair = Pair { a, b, n };
    let redge = b.r.last().unwrap().min(*a.r.last().unwrap());
    for ray in rays.iter_mut() {
        if ray.done {
            continue;
        }
        let mut y = [ray.u, ray.r, ray.p, ray.ang];
        let mut guard = 0usize;
        while y[0] < b.u {
            guard += 1;
            if guard > 2_000_000 {
                break;
            }
            let k1 = pair.rhs(ray.l, &y);
            let rate = [(y[1] / k1[1].abs().max(1e-300)), (y[2].abs() / k1[2].abs().max(1e-300)), (1.0 / k1[3].abs().max(1e-300))];
            let mut h = cstep * rate[0].min(rate[1]).min(rate[2]);
            let land = k1[0] > 0.0 && y[0] + k1[0] * h >= b.u;
            if land {
                h = (b.u - y[0]) / k1[0];
            }
            let add = |y: &[f64; 4], k: &[f64; 4], s: f64| [y[0] + s * k[0], y[1] + s * k[1], y[2] + s * k[2], y[3] + s * k[3]];
            let k2 = pair.rhs(ray.l, &add(&y, &k1, 0.5 * h));
            let k3 = pair.rhs(ray.l, &add(&y, &k2, 0.5 * h));
            let k4 = pair.rhs(ray.l, &add(&y, &k3, h));
            let mut ny = y;
            for i in 0..4 {
                ny[i] += h / 6.0 * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]);
            }
            if land {
                ny[0] = b.u;
            }
            ray.steps += 1;
            let going_out = ny[1] > y[1];
            if ny[1] >= ray.rexit && going_out {
                let f = ((ray.rexit - y[1]) / (ny[1] - y[1])).clamp(0.0, 1.0);
                ny[3] = y[3] + f * (ny[3] - y[3]);
                ny[1] = ray.rexit;
                y = ny;
                ray.done = true;
                break;
            }
            y = ny;
            if y[1] >= redge {
                ray.done = true;
                ray.edge = true;
                break;
            }
            if y[1] <= a.r[2].max(b.r[2]) || !y[1].is_finite() {
                ray.done = true;
                ray.edge = true;
                break;
            }
        }
        ray.u = y[0];
        ray.r = y[1];
        ray.p = y[2];
        ray.ang = y[3];
    }
}

/// a ray at angle psi from the outward direction at radius r on a slice with the local g
pub fn spawn(r: f64, psi: f64, g: f64, u: f64, rexit: f64, group: usize) -> Ray {
    Ray { u, r, p: -(1.0 - psi.cos()) / g.sqrt(), ang: 0.0, l: r * psi.sin(), rexit, group, done: false, edge: false, steps: 0 }
}

/// 1 - g and the held-still ring indicator M = r a'/a of the static extension of the slice:
/// (n - 1)(1 - g) / (2 g) + r^2 f_r^2; a ring needs M = 1
pub fn ring_indicator(n: f64, r: f64, g: f64, phir: f64) -> f64 {
    (n - 1.0) * (1.0 - g) / (2.0 * g) + r * r * phir * phir
}
