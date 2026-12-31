import re, sys, zlib, collections
data = open(sys.argv[1], 'rb').read()
body = None
for m in re.finditer(rb'stream\r?\n(.*?)endstream', data, re.S):
    try:
        s = zlib.decompressobj().decompress(m.group(1))
    except zlib.error:
        continue
    if body is None or len(s) > len(body):
        body = s
t = body.decode('latin1')
colour = None
paths = []
for tok in re.finditer(r'([\d.]+) ([\d.]+) ([\d.]+) RG|((?:-?[\d.]+\s+-?[\d.]+\s+[ml]\s+)+)S|8 0 0 -8 ([\d.-]+) ([\d.-]+) Tm\s+/f-0-0 1 Tf\s+(.*?)T[jJ]|1 0 0 1 (-?[\d.]+) (-?[\d.]+) cm', t, re.S):
    if tok.group(1) is not None:
        colour = (tok.group(1), tok.group(2), tok.group(3))
    elif tok.group(4) is not None:
        pts = [(float(a), float(b)) for a, b in re.findall(r'(-?[\d.]+)\s+(-?[\d.]+)\s+[ml]', tok.group(4))]
        paths.append((colour, pts))
    elif tok.group(5) is not None:
        print('text', tok.group(5), tok.group(6), tok.group(7)[:30].replace('\n', ' '))
    elif tok.group(8) is not None and (float(tok.group(8)) or float(tok.group(9))):
        print('nonzero cm', tok.group(8), tok.group(9))
print(len(paths), 'paths', collections.Counter(c for c, _ in paths))
for c, p in paths:
    if c == ('0', '0', '0'):
        print('axis', p)
g = [p for c, p in paths if c != ('0', '0', '0')]
print('mesh lengths', collections.Counter(len(p) for p in g))
for p in g[:3] + g[-3:]:
    print(len(p), p[:4], p[-2:])
