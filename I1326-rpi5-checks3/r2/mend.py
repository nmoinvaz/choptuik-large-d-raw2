def sub(path, old, new, count=1):
    s = open(path, encoding="utf-8").read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w", encoding="utf-8").write(s.replace(old, new))

p = "hp/parts_quoted.py"
sub(p, """what is quoted, and the reader decides whether it is that output's. A number needs at least --min-digits significant
digits. --selftest plants one number the README quotes (it must be found, as printed and in README's ×10 spelling) and one that no file holds
(it must not be); exit 1 when either fails; --mutate=absent plants the absent number as the quoted one, which must fail.
""", """what is quoted, and the reader decides whether it is that output's. A number needs at least --min-digits significant
digits. --selftest searches a planted line for a number, as printed and in the README's ×10 spelling (both must be found),
and for one it does not hold (must not be), and checks that the search reads README.md; exit 1 when any fails;
--mutate=absent searches for the absent number in place of the planted one, which must fail.
""")
a = open(p, encoding="utf-8").read()
s = a.index("def selftest(mutate=None):"); e = a.index("def main(argv):")
a = a[:s] + '''def selftest(mutate=None):
    idx = index([("planted", ["Δ(250) = 1.684955205949, E 8.46×10⁻¹¹"])])
    got = find("9.87654321e-99" if mutate == "absent" else "1.684955205949", idx)
    sup = find("8.46e-11", idx)
    none = find("9.87654321e-99", idx)
    readme = any(r == "README.md" for r, _ in corpus())
    ok = bool(got) and bool(sup) and not none and readme
    print(f"selftest: the planted 1.684955205949 found {len(got)}x, 8.46e-11 as 8.46×10⁻¹¹ found {len(sup)}x, the absent number "
          f"{len(none)}x, README.md {'read' if readme else 'not read'}: " + ("ok" if ok else "FAIL"))
    return 0 if ok else 1


''' + a[e:]
open(p, "w", encoding="utf-8").write(a)

p = "solver/matter/plot_one_strength.py"
sub(p, '''one and exits 1 when they differ (--mutate=drop leaves one point out).  Stdlib only."""''',
    '''one, keeping the stored picture's machine line, and exits 1 when they differ (--mutate=drop leaves one point out).  Stdlib only."""''')
sub(p, "import csv\nimport os\nimport sys\n", "import csv\nimport html\nimport os\nimport re\nimport sys\n")
sub(p, "def draw(drop=False):\n    fam = load(drop)\n", '''SOURCE = "one_strength.py J 80"


def stored_machine(svg):
    """the machine line of a stored picture: the first footnote line, unless that line is already the sources"""
    m = re.search(r'<text x="16.0" [^>]*font-size="10"[^>]*>([^<]*)</text>', svg)
    line = html.unescape(m[1]) if m else ""
    return "" if line.startswith(SOURCE) else line


def draw(drop=False, machine=None):
    fam = load(drop)
''')
sub(p, 'h = G.footnote(s, ["one_strength.py J 80, c .25,', 'h = G.footnote(s, [SOURCE + ", c .25,')
sub(p, "G.host_specs(), [\"peaks above", "G.host_specs() if machine is None else machine, [\"peaks above")
sub(p, '''    text, n, keys = draw("--mutate=drop" in sys.argv)
''', '''    check = "--check" in sys.argv or "--mutate=drop" in sys.argv
    text, n, keys = draw("--mutate=drop" in sys.argv, stored_machine(open(out).read()) if check else None)
''')
sub(p, '''    if "--check" in sys.argv or "--mutate=drop" in sys.argv:
        ok =''', '''    if check:
        ok =''')

p = "lean/review/gen_react.py"
sub(p, """    python3 review/gen_react.py --src=<mode_reaction_R.txt>            writes DSS/ModeShiftReactR.lean
    python3 review/gen_react.py --src=<mode_reaction_R.txt> --check    exit 0 when the file on disk is what the source gives
                                                                        and its terms read back to the source's R1, R2
    --mutate=coef | drop | sign   changes one term of the output: --check exits 1
""", """    python3 review/gen_react.py [--src=FILE]            writes DSS/ModeShiftReactR.lean
    python3 review/gen_react.py [--src=FILE] --check    exit 0 when the file on disk is what the source gives
                                                        and its terms read back to the source's R1, R2
    --mutate=coef | drop | sign   changes one term of the output: --check exits 1
    FILE is solver/newmath/mode_reaction_R.txt when --src is not given
""")
sub(p, '''src = next((v[6:] for v in args if v.startswith("--src=")), None)''',
    '''src = next((v[6:] for v in args if v.startswith("--src=")), os.path.join(here, "..", "..", "solver", "newmath", "mode_reaction_R.txt"))''')
sub(p, '''assert src and mutate in (None, "coef", "drop", "sign")''', '''assert mutate in (None, "coef", "drop", "sign")''')

p = "solver/series_digits.py"
sub(p, '''        path = a[a.index("--check") + 1]
''', '''        path = next((v for v in a[a.index("--check") + 1:] if not v.startswith("--")),
                    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "notes", "FORMULA_FORMS.md"))
''')
sub(p, "python3 ../series_digits.py --check ../../notes/FORMULA_FORMS.md [--mutate=digit|unit|spread]",
    "python3 ../series_digits.py --check [../../notes/FORMULA_FORMS.md] [--mutate=digit|unit|spread]")

p = "hp/i1153/m_wall.py"
sub(p, "        B384 scored by criteria.md's rule", "    python3 i1153/m_wall.py score --selftest [--mutate=widen]\n        B384 scored by criteria.md's rule")
