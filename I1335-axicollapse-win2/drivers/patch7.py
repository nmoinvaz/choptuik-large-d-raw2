def edit(p, pairs):
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a, s.count(a))
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

edit('src/cone.rs', [
    ('    pub keep: f64,\n', '    pub keep: f64,\n    /// degrees up to this one use the centered stencils\n    pub centered: usize,\n'),
    ('keep: 8.0,', 'keep: 8.0,\n            centered: 2,'),
    ('fn interp(&self, nodes: &[f64], set: &Set, out: &mut Vec<f64>) {', 'fn interp(&self, nodes: &[f64], set: &Set, out: &mut Vec<f64>) {'),
    ('take_while(|k| set.l0 + 2 * k <= 2)', 'take_while(|k| set.l0 + 2 * k <= self.centered)'),
    ('    /// first point of each cell, plus the total\n', '    /// copy of Cone::centered\n    centered: usize,\n    /// first point of each cell, plus the total\n'),
    ('        let p = &mut self.work.pts;\n', '        let p = &mut self.work.pts;\n        p.centered = self.centered;\n'),
])
edit('src/main.rs', [
    ('cone.keep = a.num("keep", cone.keep);', 'cone.keep = a.num("keep", cone.keep);\n    cone.centered = a.int("centered", cone.centered);'),
    ('--keep K (node i keeps l <= 2 and l (l + n - 1) <= K i)', '--keep K (node i keeps l <= 2 and l (l + n - 1) <= K i),\n  --centered L (degrees up to L use centered stencils)'),
])
edit('../axi_tests.py', [
    ('''    python3 axi_tests.py BIN --mutate=seed                      an l = 2 part of 1e-6: the round-data test must fail
''', '''    python3 axi_tests.py BIN --mutate=seed                      an l = 2 part of 1e-6: the round-data test must fail
    python3 axi_tests.py BIN --mutate=centered|nofilter         centered stencils for every degree, or no filter at
                                                                the center: the spectral test must blow up
'''),
    ('assert mutate in ("", "shear", "laplacian", "twist", "weight", "seed"), mutate', 'assert mutate in ("", "shear", "laplacian", "twist", "weight", "seed", "centered", "nofilter"), mutate'),
    ('''    weight = ["--weight", "legendre"] if mutate == "weight" else []
''', '''    weight = ["--weight", "legendre"] if mutate == "weight" else []
    center = {"centered": ["--centered", 100], "nofilter": ["--keep", 1e9]}.get(mutate, [])
'''),
    ('''                                               "--amp", 0.02] + drop
''', '''                                               "--amp", 0.02] + drop + center
'''),
])
