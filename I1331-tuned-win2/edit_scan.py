p = 'solver/matter/near_tuned.py'
s = open(p, encoding='utf-8', newline='').read()


def swap(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


swap('def scan(base, lo, hi, n, folder, procs, kw, like=""):', 'def scan(base, lo, hi, n, folder, procs, kw, like="", at=()):')
swap('''    """runs at n values of p from lo to hi, or at every p of the runs in the folder like, into folder, and
    folder/scan.json; prints where the label changes"""''',
     '''    """runs at n values of p from lo to hi, at every p of the runs in the folder like, or at the values at, into
    folder, and folder/scan.json, which keeps the runs it already lists; prints where the label changes among these"""''')
swap('''    if like:
        ps =''', '''    if at:
        ps = sorted(at)
    elif like:
        ps =''')
swap('''    with open(os.path.join(folder, "scan.json"), "w", newline="\\n") as f:
        json.dump(dict(base=os.path.basename(base), settings=kw, runs=got,''', '''    runs = sorted({v[0]: v for v in scanned(folder) + [list(v) for v in got]}.values())
    with open(os.path.join(folder, "scan.json"), "w", newline="\\n") as f:
        json.dump(dict(base=os.path.basename(base), settings=kw, runs=runs,''')
swap('''int(kw.get("procs", 11)), more, kw.get("like", ""))''',
     '''int(kw.get("procs", 11)), more, kw.get("like", ""),
                    [float(v) for v in kw["ps"].split(",")] if "ps" in kw else ())''')
swap('''    near_tuned.py scan --data=base.npz --like=DIR --dir=OUT   (every p of DIR's runs)''',
     '''    near_tuned.py scan --data=base.npz --like=DIR --dir=OUT   (every p of DIR's runs; or --ps=P1,P2,.. added to OUT)''')
open(p, 'w', encoding='utf-8', newline='').write(s)
