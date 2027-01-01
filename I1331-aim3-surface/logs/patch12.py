p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


# the field table is not used by anything
sub('''    fl = ["run,end,u,T_minus_u,phi_center,T_minus_u_dphidu,mu_max"]
''', '')
a = s.index('                if rid in kw.get("field", "").split(","):')
b = s.index('    rf = ["solution,J,Delta', a)
s = s[:a] + s[b:]
sub('("runs", ru), ("zeros", zr), ("field", fl), ("refs", rf)', '("runs", ru), ("zeros", zr), ("refs", rf)')
sub("""    and 3), aim_three_field.csv (the field at the center, for --field) and aim_three_refs.csv (the three reference states) from the
    border runs""", """    and 3) and aim_three_refs.csv (the three reference states) from the
    border runs""")
sub('aim_three.py table --refs=FILE,FILE --dir=DIR [--out=data] [--field=NAME,...]     (CSV files from DIR\'s runs)',
    'aim_three.py table --refs=FILE,FILE --dir=DIR,... [--out=data]                  (CSV files from the DIRs\' runs)')
a = s.index('The stored CSV files come from, with RAW')
b = s.index('The cone.  With', a)
s = s[:a] + '''The stored CSV files in solver/matter/data come from, with RAW the folder I1331-aim3-surface of choptuik-large-d-raw2:
    aim_three.py table --refs=RAW/refs/refs3_J80.npz,RAW/refs/refs3_J60.npz
                       --dir=RAW/runs,RAW/runs_f64,RAW/runs_f64_m12,RAW/ctrl,RAW/ctrl12,RAW/q,RAW/q12,RAW/known
        writes aim_three_runs.csv, aim_three_zeros.csv and aim_three_refs.csv
    aim_three.py exterior --cone=RAW/cone/s3_zero14.txt --refs=RAW/refs/refs3_J80.npz
        writes aim_three_exterior.csv

''' + s[b:]
open(p, 'w', encoding='utf-8', newline='\n').write(s)
