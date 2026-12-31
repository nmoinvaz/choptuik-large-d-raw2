import subprocess
p = 'D:/choptuik-ringswing-out/REPORT.md'
s = open(p, encoding='utf-8').read()
log = subprocess.run(['git', '-C', 'D:/choptuik-ringswing', 'log', '--reverse', '--format=* `%h` %s', 'origin/main..HEAD'],
                     capture_output=True, text=True, encoding='utf-8').stdout.strip()
assert s.count('## COMMITS') == 1 and s.count('\nCOMMANDS\n') == 1
s = s.replace('## COMMITS', '## Commits (branch `wip/i1335-ringswing`, pushed)\n\n' + log)
rows = [
    ('sample STATES/*.rts', '0, `PASS every state sampled` (43; 19 for solution 4)', 'corrupt state file: 1, `FAIL every state sampled`'),
    ('loo', '0, worst 2.5e-4 in a', '`period` 1, `FAIL solution 1 interpolation ... 1.1e-01`'),
    ('planted', '0, all checks passed', '`period` 1 (rotation number), `bracket`, `harmonic` 1 (series), `kappa` 1 (normal form)'),
    ('derive', '0, all checks passed', '`generator`, `bracket`, `fold` 1 (order 1, order 2, fold formula)'),
    ('count', '1, `FAIL 1last bar: within 0.05 at the last stored D` (the two bars only)', '`period` 1 (`stable ring tends to`), `end` 1 (`FAIL 1last end`)'),
    ('ends', '0, all checks passed', '`s0` 1 (`true end with s = 0`), `harmonic` 1 (`true end at s = 1`), `join` 1 (`reaches the averaged end`)'),
    ('drive', '0, table only, no check', ''),
    ('resonant', '0, table only, no check', ''),
    ('normal', '0, all checks passed', '`pump` 1, `FAIL ... highest weight lands ... 1.9e-05 (bar 1e-06)`'),
    ('means', '0, all checks passed', '`swap` 1, `FAIL 2second rho^-2 average against swings.txt`'),
    ('average', '0, all checks passed', '`harmonic`, `bracket` 1 (`harmonics add up to the bracket`)'),
    ('second', '0, all checks passed', '`family` 1, `FAIL 2second static rotation number`'),
    ('periods, curve, predict', '0, table only, no check', ''),
    ('blind', '0, `PASS ... closes the same ray` (distance 6.4e-9)', '`period` 1 (`closes the same ray`), `guess` 1 (`reaches full pulsing`), `rings` 1 (`both rings followed`)'),
    ('plot_ring_resonance.py --check', '0, both figures current', '`drop` 1'),
]
table = 'Full argument lists are in section 10 of the note.\n\n| command | plain run | controls, each exit 1 |\n|---|---|---|\n'
table += ''.join(f'| `{a}` | {b} | {c} |\n' for a, b, c in rows)
table += '''
Also exit 0 from the root: `wrap_prose.py --since origin/main`, `proof_status_lint.py`, `check_links.py`,
`make_doc_index.py check`, `check_csv_makers.py`, `check_terms.py`, `solver/proof/check_la_sites.py`.

Every tracked table that was rerun by its documented command came out byte for byte the same.'''
s = s.replace('\nCOMMANDS\n', '\n' + table + '\n')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
