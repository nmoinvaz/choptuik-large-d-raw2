p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


sub('''            j = json.load(open(path, encoding="utf-8"))
            if "failed" in j:''', '''            j = json.load(open(path, encoding="utf-8"))
            # the float64 runs of a start carry their margin: the same name is a double-double run's too
            rid = name + ("" if j.get("dd") else f"_f64_m{j['margin']:g}") + ("_aim" if j["aim"] else "")
            if "failed" in j:''')
a = s.index('def table(kw):')
b = s.index('def read_rows(data, stem):')
t = s[a:b]
t = t.replace('ru.append(f"{name},', 'ru.append(f"{rid},').replace('zr.append(f"{name},', 'zr.append(f"{rid},').replace('fl.append(f"{name},', 'fl.append(f"{rid},')
t = t.replace('if name in kw.get("field", "").split(","):', 'if rid in kw.get("field", "").split(","):')
s = s[:a] + t + s[b:]
open(p, 'w', encoding='utf-8', newline='\n').write(s)
