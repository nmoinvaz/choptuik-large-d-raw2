import re
p = 'src/main.rs'
s = open(p, encoding='utf-8').read()
def sub(a, b, count=1):
    global s
    assert s.count(a) == count, (a, s.count(a))
    s = s.replace(a, b)

sub('''    let ny = cone.basis.y.len();
    let alpha = cone.basis.alpha;
    let r = uniform(nr, a.num("rmax", 4.0));''', '''    let ny = cone.basis.y.len();
    // the harmonic of the equations' dimension, whatever weight the basis has
    let alpha = 0.5 * (n - 1.0);
    let r = uniform(nr, a.num("rmax", 4.0));''')
sub('''    println!("u {:.6} nodes {} rel {:.6e}", st.u, st.r.len(), err / size);''', '''    // a flat wave of one degree puts nothing into the other degrees
    let top = |k: usize| {
        st.psi
            .iter()
            .skip(k)
            .step_by(nl)
            .fold(0.0f64, |m, x| m.max(x.abs()))
    };
    let mix = (0..nl).filter(|&k| 2 * k != l).map(top).fold(0.0, f64::max) / top(l / 2);
    println!(
        "u {:.6} nodes {} rel {:.6e} mix {:.6e}",
        st.u,
        st.r.len(),
        err / size,
        mix
    );''')

# the debugging aids
s = re.sub(r',\s*a\.int\("trace", 0\),?\s*\)', ')', s)
a = s.index('        steps += 1;\n        if trace > 0')
b = s.index('        if !st.psi', a)
s = s[:a] + s[b:]
s = s.replace('    let mut steps = 0;\n', '')
s = re.sub(r',\s*trace: usize,?\s*\)', ')', s)
a = s.index('                if a.int("dump", 0) == 1')
b = s.index('                let d = ', a) if False else s.index('                }\n', s.index('println!("node {i} r', a)) + len('                }\n')
s = s[:a] + s[b:]
open(p, 'w', encoding='utf-8', newline='\n').write(s)
