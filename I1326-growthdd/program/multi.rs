//! the same equations on multishoot's closed orbits
use crate::flow::{stage, tangent, Stage};
use crate::grid::{f, Grid};
use crate::{carry, Rows, Sol};
use multidouble::dd::DD;
use multidouble::native::DV;
use multishoot::flow::{Flow, StepOpts};
use multishoot::orbit::{ClosedOrbit, MultiplierOpts, Orbit, OrbitOpts, Pieces};
use std::sync::Arc;

struct F(Arc<Grid>);
impl Flow for F {
    type Stage = Stage;
    fn len(&self) -> usize {
        self.0.mm
    }
    fn rhs(&self, y: &[DD]) -> (Vec<DD>, Stage) {
        let s = stage(&self.0, y);
        (s.out.clone(), s)
    }
    fn tangent(&self, at: &Stage, z: &[DV], w: usize, out: &mut [DV]) {
        tangent(&self.0, at, z, w, out)
    }
}
struct P {
    g: Vec<F>,
    maps: Vec<Rows>,
}
impl Pieces for P {
    type Flow = F;
    fn count(&self) -> usize {
        self.g.len()
    }
    fn flow(&self, j: usize) -> &F {
        &self.g[j]
    }
    fn join(&self, j: usize, end: Vec<DD>) -> Vec<DD> {
        let v = carry(&self.maps[j], &end, self.g[j].0.m - 1);
        if j + 1 == self.g.len() { v.into_iter().map(|v| -v).collect() } else { v }
    }
}
pub fn solve(s: Sol, rtol: f64, stable: f64, hold: f64, tol: f64) -> bool {
    let t = std::time::Instant::now();
    let p = P { maps: s.maps(), g: s.g.iter().map(|g| F(g.clone())).collect() };
    let start = Orbit { starts: s.u.clone(), time: s.h };
    let mut o = OrbitOpts { steps: StepOpts { rtol, atol: rtol / 100.0, stable, bound: 1e3, ..StepOpts::default() }, hold, ..OrbitOpts::default() };
    o.newton.tol_dz = tol;
    println!("start period {}", (start.time * f(2.0)).to_sci(20));
    match ClosedOrbit::solve(&p, &start, &o) {
        Ok((x, r)) => {
            for n in &r.newton {
                println!("  |F| {:?} lambda {:?} next {:?} {:?}", n.fnorm.iter().map(|v| format!("{v:.1e}")).collect::<Vec<_>>(), n.scale, n.dz_bar.iter().map(|v| format!("{v:.1e}")).collect::<Vec<_>>(), n.stop);
            }
            println!("matrices {}", r.matrices); println!("{} period {} steps {} step error {:.2} {:.0} s", if r.converged { "SOLVED" } else { "NOT SOLVED" }, (x.time * f(2.0)).to_sci(24), r.steps, r.step_error, t.elapsed().as_secs_f64());
            r.converged
        }
        Err(e) => {
            println!("ERROR {e}");
            false
        }
    }
}

pub fn rates(s: Sol, rtol: f64, stable: f64, count: usize) {
    let t = std::time::Instant::now();
    let p = P { maps: s.maps(), g: s.g.iter().map(|g| F(g.clone())).collect() };
    let at = Orbit { starts: s.u.clone(), time: s.h };
    let o = ClosedOrbit::new(&p, &at, StepOpts { rtol, atol: rtol / 100.0, stable, bound: 1e3, ..StepOpts::default() }).unwrap();
    let m = o.multipliers(&at, count, &MultiplierOpts { extra: 20, turns: 60, tol: 1e-10 }).unwrap();
    println!("converged {} in {} turns, nearest multiplier to 1 off by {:?}, {:.0} s", m.converged, m.turns, m.neutral, t.elapsed().as_secs_f64());
    for v in &m.values {
        println!("  rate {:+.9} phase {:+.6} residual {:.0e} change {:.0e}", v.rate(s.h).hi, v.im.hi.atan2(v.re.hi), v.residual, v.change);
    }
}
