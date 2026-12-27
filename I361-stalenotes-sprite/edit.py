import sys, csv, re
# usage: edit.py file old new source   (old must occur exactly once)
f, old, new, src = sys.argv[1:5]
p = '/home/sprite/wstalenotes/' + f
t = open(p, encoding='utf-8').read()
n = t.count(old)
assert n == 1, f"{n} matches for {old!r}"
line = t[:t.index(old)].count('\n') + 1
open(p, 'w', encoding='utf-8').write(t.replace(old, new))
with open('/home/sprite/outstalenotes/changes.csv', 'a', newline='') as c:
    csv.writer(c).writerow([f, line, old, new, src])
print('ok', f, line)
