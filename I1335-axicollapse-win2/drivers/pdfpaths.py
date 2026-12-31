import re, sys, zlib, collections
data = open(sys.argv[1], 'rb').read()
streams = []
for m in re.finditer(rb'stream\r?\n(.*?)endstream', data, re.S):
    try:
        streams.append(zlib.decompressobj().decompress(m.group(1)))
    except zlib.error:
        streams.append(m.group(1))
for s in streams:
    print(len(s), s[:600].decode('latin1').replace('\n', ' | '))
    ops = collections.Counter(re.findall(rb'(?<![\w.])([a-zA-Z]{1,3}\*?)(?=\s)', s))
    print(ops.most_common(12))
