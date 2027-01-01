"""Keep the records whose title or abstract speaks of rests, transitions or static states between echoes."""
import re, sys
rows, seen = [], set()
for line in open(sys.argv[1]):
    key, ident, title, ab = (line.rstrip("\n").split("\t") + [""])[:4]
    ident = re.sub(r"v\d+$", "", ident)
    if ident not in seen:
        seen.add(ident)
        rows.append((ident, title, ab))
echo = re.compile(r"self[- ]similar|self[- ]similarity|Choptuik|critical collapse|critical (phenomen|behaviou?r)", re.I)
rest = re.compile(r"plateau|quasi[- ]?static|static (solution|state|phase|configuration)|heteroclinic|homoclinic|"
                  r"limit cycle|intermitten|long[- ]lived|transitions? (between|from)|passage|bounce|Kasner|"
                  r"long (period|rest|phase|time)|echoing (structure|behaviou?r)", re.I)
hits = [r for r in rows if echo.search(r[1] + " " + r[2]) and rest.search(r[1] + " " + r[2])]
print(len(rows), "unique;", len(hits), "kept")
for ident, title, ab in hits:
    m = rest.search(title + " " + ab)
    t = title + " " + ab
    print(ident, "|", title, "|", t[max(0, m.start() - 110):m.end() + 90])
