"""each input state of the runs near D = 3 and of solution 4 below 3.9, with where it is stored (by content hash); run: low_states.py > in/low_states.txt"""
import glob, hashlib, os, subprocess
repos = {'raw': ('D:/choptuik-large-d-raw', 'origin/main'), 'raw2': ('D:/choptuik-ringswing-raw2', 'origin/main')}
blobs, tars = {}, {}
for tag, (path, ref) in repos.items():
    for line in subprocess.run(['git', '-C', path, 'ls-tree', '-r', ref], capture_output=True, text=True, encoding='utf-8').stdout.splitlines():
        meta, name = line.split('\t', 1)
        blobs.setdefault(meta.split()[2], f'{tag}:{name}')
for root, _, files in os.walk('in/s1low/x'):
    for f in files:
        if f.endswith('.rts'):
            data = open(os.path.join(root, f), 'rb').read()
            tars.setdefault(hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest(), (root.replace('\\', '/').replace('in/s1low/x', '').strip('/'), f))
for f in sorted(glob.glob('in/s1low/pick/*.rts') + glob.glob('in/low/s[23]_*.rts') + glob.glob('in/s4low/*.rts')):
    data = open(f, 'rb').read(); h = hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()
    where = blobs.get(h)
    if not where and h in tars:
        d, n = tars[h]
        where = f'raw2:I1328-rt-low-grids/*/states*.tar.xz member {d}/{n}'
    print(os.path.basename(f), where or 'NOT FOUND')
