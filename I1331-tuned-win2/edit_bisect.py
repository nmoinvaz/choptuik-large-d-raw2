p = 'solver/matter/near_tuned.py'
s = open(p, encoding='utf-8', newline='').read()


def swap(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


swap('''    the first hi side after it. Writes folder/bisect.json after every round"""''',
     '''    the first hi side after it. Writes folder/bisect.json after every round, keeping the runs an earlier bisection with
    the same settings listed there"""''')
swap('''    def write(side, undecided=()):
        with open(os.path.join(folder, "bisect.json"), "w", newline="\\n") as f:''', '''    earlier = os.path.join(folder, "bisect.json")
    if os.path.exists(earlier):
        with open(earlier) as f:
            E = json.load(f)
        if E["settings"] == kw and E["base"] == os.path.basename(base):
            log = E["runs"]

    def write(side, undecided=()):
        with open(os.path.join(folder, "bisect.json"), "w", newline="\\n") as f:''')
swap('''undecided=list(undecided), settings=kw, runs=log, seconds=''',
     '''undecided=list(undecided), settings=kw, runs=list({v[0]: v for v in log}.values()), seconds=''')
open(p, 'w', encoding='utf-8', newline='').write(s)
