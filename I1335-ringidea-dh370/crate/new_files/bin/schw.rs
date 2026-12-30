use null_collapse::rays::{advance, spawn, Slice};
use std::env;

// schw n r0 rexit cstep psi... : Schwarzschild exterior, horizon at r = 1, rays from r0; prints psi, angle, done, plunged
fn main() {
    let a: Vec<f64> = env::args().skip(1).map(|x| x.parse().unwrap()).collect();
    let (n, r0, rexit, cstep) = (a[0], a[1], a[2], a[3]);
    let m = 4000usize;
    let (lo, hi) = (1.2f64, rexit * 1.5);
    let r: Vec<f64> = (0..m).map(|i| lo * (hi / lo).powf(i as f64 / (m - 1) as f64)).collect();
    let g: Vec<f64> = r.iter().map(|x| 1.0 - x.powf(1.0 - n)).collect();
    let mk = |u: f64| Slice { u, r: r.clone(), g: g.clone(), phir: vec![0.0; m], delta: vec![0.0; m] };
    let (s0, s1) = (mk(0.0), mk(1e9));
    let gr0 = 1.0 - r0.powf(1.0 - n);
    for &psi in &a[4..] {
        let mut ray = vec![spawn(r0, psi, gr0, 0.0, rexit, 0)];
        advance(&mut ray, &s0, &s1, n, cstep);
        println!("{:.17e} {:.17e} {} {}", psi, ray[0].ang, ray[0].done, ray[0].edge);
    }
}
