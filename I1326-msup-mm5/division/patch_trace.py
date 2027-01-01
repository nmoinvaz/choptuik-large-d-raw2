#!/usr/bin/env python3
"""Patch a copy of sigma_ms's src/model.rs in place: patch_trace.py model.rs
SIGMA_TRACE=file: every quad-double value of the centre series at orders k <= 5, in computation order, lane by lane,
all four parts as hex, and its double-double constants. SIGMA_QD_CONSTS=1: the constants al, mu and 1/det of the
order-k p, m system made in the lane's precision instead of double-double."""
import sys

path = sys.argv[1]
src = open(path).read()


def put(old, new, count=1):
    global src
    if src.count(old) != count:
        raise SystemExit(f"{old!r}: found {src.count(old)}, wanted {count}")
    src = src.replace(old, new)


helpers = '''
fn trace_write(line: String) {
    use std::io::Write;
    if let Ok(p) = std::env::var("SIGMA_TRACE") {
        let mut f = std::fs::OpenOptions::new().create(true).append(true).open(p).unwrap();
        writeln!(f, "{line}").unwrap();
    }
}

/// a quad-double lane value, all lanes and parts
fn tr<T: Lane, const B: usize>(k: usize, name: &str, x: &Fl<T, B>) {
    if k > 5 {
        return;
    }
    if let Some(q) = (x as &dyn Any).downcast_ref::<Fl<multidouble::qv::QV<Native>, B>>() {
        let mut c: [Vec<f64>; 4] = std::array::from_fn(|_| vec![0.0; 8 * B]);
        let [a, b, d, e] = &mut c;
        q.store_parts_qd([a, b, d, e]);
        for j in 0..8 * B {
            trace_write(format!(
                "q {k} {name} {j} {:016x} {:016x} {:016x} {:016x}",
                c[0][j].to_bits(), c[1][j].to_bits(), c[2][j].to_bits(), c[3][j].to_bits()
            ));
        }
    }
}

fn trd(k: usize, name: &str, x: DD) {
    trace_write(format!("d {k} {name} 0 {:016x} {:016x}", x.hi.to_bits(), x.lo.to_bits()));
}

/// Centre-series coefficients'''
put("\n/// Centre-series coefficients", helpers)

put("""        cc[k] = rc / ik;
        if k == 1 {""", """        cc[k] = rc / ik;
        tr(k, "q2", &q2[k]);
        tr(k, "aa", &aa[k]);
        tr(k, "cc", &cc[k]);
        if k == 1 {""")

start = src.index("        let al = nh - nh / DD::from_f64(kf);")
end = src.index("        qq[k] = (pp[k] + mm[k]).mulf(0.5) / ik;")
old_block = src[start:end]
new_block = '''        tr(k, "r3", &r3);
        tr(k, "r4", &r4);
        tr(k, "invc", &invc);
        let al = nh - nh / DD::from_f64(kf);
        let mu11 = DD::from_f64(1.0 - kf) - al;
        let mu12 = -al;
        let mu21 = al;
        let mu22 = DD::from_f64(kf - 1.0) + al;
        let det = mu11 * mu22 - mu12 * mu21;
        let idel = DD::ONE / det;
        if k <= 80 {
            trd(k, "nh", nh);
            trd(k, "al", al);
            trd(k, "mu11", mu11);
            trd(k, "mu22", mu22);
            trd(k, "det", det);
            trd(k, "idel", idel);
        }
        if std::env::var_os("SIGMA_QD_CONSTS").is_some() {
            let nhl = Fl::<T, B>::splat(nh);
            let al = nhl - nhl / Fl::splat(DD::from_f64(kf));
            let mu11 = Fl::splat(DD::from_f64(1.0 - kf)) - al;
            let mu12 = -al;
            let mu21 = al;
            let mu22 = Fl::splat(DD::from_f64(kf - 1.0)) + al;
            let idel = one / (mu11 * mu22 - mu12 * mu21);
            pp[k] = ((r4 * mu12 - r3 * mu22) * invc) * idel;
            mm[k] = ((r3 * mu21 - r4 * mu11) * invc) * idel;
        } else {
            pp[k] = ((r4.muls(mu12) - r3.muls(mu22)) * invc).muls(idel);
            mm[k] = ((r3.muls(mu21) - r4.muls(mu11)) * invc).muls(idel);
        }
        tr(k, "pp", &pp[k]);
        tr(k, "mm", &mm[k]);
'''
assert "pp[k] = ((r4.muls(mu12)" in old_block
src = src[:start] + new_block + src[end:]

put("""    let s = centre_series(ctx, q1, c0, omega, rate);
    let x = DD::from_f64(ctx.nodes[0]).mul_pwr2(1.0 / series_scale(ctx.nodes[0]));
    s.iter().map(|f| horner(f, x)).collect()""", """    let s = centre_series(ctx, q1, c0, omega, rate);
    let x = DD::from_f64(ctx.nodes[0]).mul_pwr2(1.0 / series_scale(ctx.nodes[0]));
    let out: State<T, B> = s.iter().map(|f| horner(f, x)).collect();
    for (name, f) in ["P", "Mm", "A", "C", "Psi"].iter().zip(out.iter()) {
        tr(0, name, f);
    }
    tr(0, "q1", q1);
    tr(0, "c0", c0);
    out""")
if "use multidouble::native::" not in src or "Native" not in src:
    src = "use multidouble::native::Native;\n" + src
open(path, "w").write(src)
