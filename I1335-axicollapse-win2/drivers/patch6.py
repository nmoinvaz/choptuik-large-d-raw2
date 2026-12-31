import re
p = 'src/main.rs'
s = open(p, encoding='utf-8').read()
s, k = re.subn(r'    let mut r = uniform\(nr, a\.num\("rmax", 3\.0\)\);\n    // nodes moved inward.*?\n    let shift = .*?\n    r\.iter_mut\(\)\.skip\(1\)\.for_each\(\|x\| \*x -= shift\);\n', '    let r = uniform(nr, a.num("rmax", 3.0));\n', s, flags=re.S)
assert k == 1
s, k = re.subn(r'\n    if a\.int\("where", 0\) == 1 \{\n.*?\n    \}', '', s, flags=re.S)
assert k == 1
s, k = re.subn(r'\n    let mut at = \[0\.0f64; 7\];', '', s)
assert k == 1
s, k = re.subn(r'if d > err\[q\] \|\| d\.is_nan\(\) \{\s*err\[q\] = d;\s*at\[q\] = st\.r\[i\];\s*\}', 'if d > err[q] || d.is_nan() {\n                    err[q] = d;\n                }', s)
assert k == 1
open(p, 'w', encoding='utf-8', newline='\n').write(s)
