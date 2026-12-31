import re, sys, zlib, collections
data = open(sys.argv[1], 'rb').read()
body = b''
for m in re.finditer(rb'stream\r?\n(.*?)endstream', data, re.S):
    try:
        body = max(body, zlib.decompressobj().decompress(m.group(1)), key=len)
    except zlib.error:
        pass
t = body.decode('latin1')
ops = collections.Counter(re.findall(r'(?<![\w.])([a-zA-Z]{1,3}\*?)(?=\s)', t))
print(ops.most_common(16))
colour = None
for tok in re.finditer(r'([\d.]+) ([\d.]+) ([\d.]+) RG|(\[[^\]]*\]) [\d.]+ d|((?:-?[\d.]+\s+-?[\d.]+\s+[ml]\s+)+)S|Tm\s+/\S+ 1 Tf\s+(.*?)T[jJ]|8 0 0 -8 ([\d.-]+) ([\d.-]+) Tm', t, re.S):
    if tok.group(1):
        colour = tok.group(1, 2, 3)
    elif tok.group(5):
        p = [(float(a), float(b)) for a, b in re.findall(r'(-?[\d.]+)\s+(-?[\d.]+)\s+[ml]', tok.group(5))]
        print('path', colour, len(p), p[0], p[-1])
    elif tok.group(7):
        print('at', tok.group(7), tok.group(8))
    elif tok.group(6):
        print('  text', tok.group(6)[:30].replace('\n', ' '))
