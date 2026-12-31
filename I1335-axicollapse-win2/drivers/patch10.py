p = 'src/cone.rs'
s = open(p, encoding='utf-8').read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)

# derivative and dissipation weights: once per grid
a = s.index("/// d/dr of each column of f[node * nm + k]\npub fn node_derivative")
b = s.index('/// out[row * ny + j] = sum_k')
s = s[:a] + '''/// d/dr of each column of f[node * nm + k]
pub fn node_derivative(r: &[f64], f: &[f64], nm: usize, out: &mut Vec<f64>) {
    let w: Vec<(usize, [f64; 5])> = derivative_weights(r);
    apply::<5>(&w, f, nm, out);
}

fn derivative_weights(r: &[f64]) -> Vec<(usize, [f64; 5])> {
    let m = r.len();
    (0..m)
        .map(|i| {
            let s = i.saturating_sub(2).min(m - 5);
            (s, deriv5(&r[s..s + 5], i - s))
        })
        .collect()
}

/// Sixth-order dissipation from the divided difference over seven nodes, so that it vanishes on quintics however
/// the nodes are spaced. On equal spacing it is eps / (64 h) times the sixth difference. None at the center node.
fn dissipation_weights(r: &[f64], eps: f64) -> Vec<(usize, [f64; 7])> {
    let m = r.len();
    let mut out = vec![(0, [0.0; 7]); m];
    for (i, o) in out.iter_mut().enumerate().skip(1) {
        let s = i.saturating_sub(3).min(m - 7);
        let h = (r[s + 6] - r[s]) / 6.0;
        let scale = eps * 720.0 * h.powi(5) / 64.0 / h.powi(6);
        let w = std::array::from_fn(|j| {
            let p: f64 = (0..7)
                .filter(|&a| a != j)
                .map(|a| (r[s + j] - r[s + a]) / h)
                .product();
            scale / p
        });
        *o = (s, w);
    }
    out
}

/// out[i * nm + k] = sum_j w_i[j] f[(s_i + j) * nm + k]
fn apply<const K: usize>(w: &[(usize, [f64; K])], f: &[f64], nm: usize, out: &mut Vec<f64>) {
    out.clear();
    out.resize(w.len() * nm, 0.0);
    add_applied(w, f, nm, out);
}

fn add_applied<const K: usize>(w: &[(usize, [f64; K])], f: &[f64], nm: usize, out: &mut [f64]) {
    for (i, (s, w)) in w.iter().enumerate() {
        for j in 0..K {
            for k in 0..nm {
                out[i * nm + k] += w[j] * f[(s + j) * nm + k];
            }
        }
    }
}

''' + s[b:]
a = s.index('/// Sixth-order dissipation from the divided difference over seven nodes, so that it vanishes on quintics however\n/// the nodes are spaced. On equal spacing it is eps / (64 h) times the sixth difference.\nfn dissipate(')
b = s.index('/// One classical Runge-Kutta step')
s = s[:a] + s[b:]
sub('''        node_derivative(&st.r, &st.psi, nl, &mut aux.psir);
        node_derivative(&st.r, &st.f, nf, &mut aux.fr);
''', '''        let slopes = derivative_weights(&st.r);
        apply(&slopes, &st.psi, nl, &mut aux.psir);
        apply(&slopes, &st.f, nf, &mut aux.fr);
''')
sub('''            dissipate(&st.r, &st.psi, nl, ko, &mut out.psi);
            dissipate(&st.r, &st.f, nf, ko, &mut out.f);''', '''            let damping = dissipation_weights(&st.r, ko);
            add_applied(&damping, &st.psi, nl, &mut out.psi);
            add_applied(&damping, &st.f, nf, &mut out.f);''')

# no b when the angular basis has none
a = s.index('        // b, through Q_b')
b = s.index('        // B, through Q_B')
block = s[a:b]
s = s[:a] + '''        if nbm == 0 {
            for x in [&mut aux.br, &mut aux.b] {
                x.clear();
            }
            for q in [BR, BRY, BV, BY] {
                v[q].clear();
                v[q].resize(np * ny, 0.0);
            }
        } else {
''' + block + '''        }
''' + s[b:]

# the two exponentials of each point, once
sub('''        // B, through Q_B = r^{n-1} B''', '''        exponentials.clear();
        exponentials.extend((0..np * ny).map(|i| {
            let mut j = base(v, i);
            j.gam = v[GAM][i];
            eqs::exps(n, &j)
        }));

        // B, through Q_B = r^{n-1} B''')
s = s.replace('            let ex = eqs::exps(n, &j);\n            eqs::src_bb(n, &j, &ex) + forced(i, 2)', '            eqs::src_bb(n, &j, &exponentials[i]) + forced(i, 2)')
assert s.count('eqs::src_bb(n, &j, &exponentials[i])') == 1
sub('''                let ex = eqs::exps(n, &j);
                pts.r[i / ny] * (eqs::src_f(n, &j, &ex, drop) + forced(i, 3))''', '''                pts.r[i / ny] * (eqs::src_f(n, &j, &exponentials[i], drop) + forced(i, 3))''')
sub('''            let ex = eqs::exps(n, &j);
            pts.r[i / ny] * (eqs::src_psi(n, &j, &ex, drop) + forced(i, 4))''', '''            pts.r[i / ny] * (eqs::src_psi(n, &j, &exponentials[i], drop) + forced(i, 4))''')
sub('    modes2: Vec<f64>,\n', '    modes2: Vec<f64>,\n    exponentials: Vec<eqs::Exps>,\n')
sub('            modes2,\n            ynode,\n        } = work;', '            modes2,\n            exponentials,\n            ynode,\n        } = work;')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
