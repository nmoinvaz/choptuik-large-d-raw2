p = 'src/run.rs'
s = open(p, encoding='utf-8').read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
sub('''pub struct Params {
''', '''pub struct Params {
    /// time step from each node's own spacing and ray speed, not the smallest spacing and the fastest ray
    pub local: bool,
''')
sub('''            cfl: 0.25,
''', '''            local: false,
            cfl: 0.25,
''')
sub('''        let mut dt = p.cfl * h / (2.0 * fastest);
''', '''        let mut dt = if p.local && !last_r.is_empty() {
            p.cfl * local_step(&st.r, &last_r, &aux.speed)
        } else {
            p.cfl * h / (2.0 * fastest)
        };
''')
sub('''        let r_old = st.r.clone();
''', '''        let r_old = st.r.clone();
        if p.local {
            last_r.clone_from(&r_old);
        }
''')
sub('''    let mut next_tau = f64::NEG_INFINITY;
''', '''    let mut next_tau = f64::NEG_INFINITY;
    let mut last_r: Vec<f64> = Vec::new();
''')
sub('''pub fn evolve(''', '''/// The smallest of spacing / (2 speed) over the nodes, with the speeds of the last cone at the radii `at`.
fn local_step(r: &[f64], at: &[f64], speed: &[f64]) -> f64 {
    let mut j = 0;
    let mut best = f64::INFINITY;
    for i in 1..r.len() {
        while j + 1 < at.len() && at[j] < r[i] {
            j += 1;
        }
        let v = (-speed[j.saturating_sub(1)]).max(-speed[j]).max(0.5);
        let gap = if i + 1 < r.len() {
            (r[i] - r[i - 1]).min(r[i + 1] - r[i])
        } else {
            r[i] - r[i - 1]
        };
        best = best.min(gap / (2.0 * v));
    }
    best
}

pub fn evolve(''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
p = 'src/main.rs'
s = open(p, encoding='utf-8').read()
a = 'every: a.int("every", d.every),'
assert s.count(a) == 1
s = s.replace(a, a + '\n        local: a.int("local", 0) != 0,')
a = '[--history FILE] [--snap FILE --ustar U --dtau D]'
assert s.count(a) == 1
s = s.replace(a, a + ' [--local 1]')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
