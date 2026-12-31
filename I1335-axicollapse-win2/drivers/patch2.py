import re
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8', newline='\n').write(s)
def sub(s, a, b):
    assert a in s, a
    return s.replace(a, b)

p = 'src/cone.rs'; s = rd(p)
s = sub(s, 'lmax: (2, 2),', 'keep: 8.0,')
s = sub(s, 'let near = self.lmax;', 'let near = (n, self.keep);')
s = sub(s, 'pub fn filter(set: &Set, v: &mut [f64], (a, b): (usize, usize)) {', 'pub fn filter(set: &Set, v: &mut [f64], (n, keep): (f64, f64)) {')
a = s.index('let lmax = (a * i)'); b = s.index('*x = 0.0;', a)
s = s[:a] + '''for (k, x) in row.iter_mut().enumerate() {
            let l = (set.l0 + 2 * k) as f64;
            if l > 2.0 && l * (l + n - 1.0) > keep * i as f64 {
                ''' + s[b:]
s = re.sub(r'filter\(&cone\.basis\.s, &mut st\.psi, cone\.lmax\);\s*filter\(&cone\.basis\.f, &mut st\.f, cone\.lmax\);', 'cone.filter_state(st);', s)
s = sub(s, '    fn set_points(&mut self, r: &[f64]) {', '''    /// removes from the state the degrees that the nodes next to the center do not keep
    pub fn filter_state(&self, st: &mut State) {
        filter(&self.basis.s, &mut st.psi, (self.n, self.keep));
        filter(&self.basis.f, &mut st.f, (self.n, self.keep));
    }

    fn set_points(&mut self, r: &[f64]) {''')
wr(p, s)

p = 'src/run.rs'; s = rd(p)
s = sub(s, 'use crate::cone::{filter, Aux, Cone, State, Stepper};', 'use crate::cone::{Aux, Cone, State, Stepper};')
s = sub(s, ', lmax: (usize, usize)) -> Vec<f64> {', ') -> Vec<f64> {')
s = sub(s, 'filter(&basis.s, &mut out, lmax);', '')
a = s.index('pub fn initial_state('); b = s.index('{', a)
s = s[:a] + 'pub fn initial_state(p: &Params, cone: &Cone, data: &Data) -> State {\n    let (n, basis) = (cone.n, &cone.basis);' + s[b+1:]
s = sub(s, 'data.sample(n, basis, &fine, lmax);', 'data.sample(n, basis, &fine);')
s = sub(s, 'data.sample(n, basis, &r, lmax);', 'data.sample(n, basis, &r);')
s = sub(s, 'State { u: 0.0, r, psi, f }', 'let mut st = State { u: 0.0, r, psi, f };\n    cone.filter_state(&mut st);\n    st')
s = re.sub(r'filter\(&cone\.basis\.s, &mut st\.psi, cone\.lmax\);\s*filter\(&cone\.basis\.f, &mut st\.f, cone\.lmax\);', 'cone.filter_state(&mut st);', s)
s = re.sub(r'if drop_inner\(&mut st, nl, nf\) \{\s*hist\.truncate\(hist\.len\(\)\);\s*\}', 'if drop_inner(&mut st, nl, nf) {\n            cone.filter_state(&mut st);\n        }', s)
wr(p, s)

p = 'src/main.rs'; s = rd(p)
a = s.index('/// The linear map over one period')
ends = [s.index(m) for m in ('/// a small shell of one degree', 'fn main() {') if s.index(m) > a]
s = s[:a] + s[min(ends):]
s = re.sub(r'\s*"monodromy" => monodromy\(&a\),', '', s)
s = sub(s, 'cone.lmax = (a.int("lfac", 2), a.int("lsub", 2));', 'cone.keep = a.num("keep", cone.keep);')
s = re.sub(r'let lmax = cone\.lmax;\s*axi_collapse::cone::filter\(&cone\.basis\.s, &mut st\.psi, lmax\);\s*axi_collapse::cone::filter\(&cone\.basis\.f, &mut st\.f, lmax\);', 'cone.filter_state(&mut st);', s)
s = sub(s, 'initial_state(&p, n, &cone.basis, &data, cone.lmax);', 'initial_state(&p, &cone, &data);')
s = s.replace('drop_inner(st, nl, nf);\n        let h', 'if drop_inner(st, nl, nf) {\n            cone.filter_state(st);\n        }\n        let h')
s = s.replace('drop_inner(&mut st, nl, nf);\n        let h', 'if drop_inner(&mut st, nl, nf) {\n            cone.filter_state(&mut st);\n        }\n        let h')
wr(p, s)
