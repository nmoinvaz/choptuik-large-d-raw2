import re,sys
R='~/outwavelow/I1335-wave-grid/logs/'
cur=None; out={}
for fn in ('zero_all.log','zero_low.log'):
    for ln in open(R+fn):
        m=re.match(r'== D (\S+) Nx (\d+) M (\d+) beta (\S+)',ln)
        if m: cur=tuple(m.groups()); out[cur]={}; continue
        m=re.search(r'D (\S+) (tensor|vector) l (\d) (even|odd) \(Nx.*?nearest 0: ([+-]?\d\.\d+e[+-]\d+)[+-]\d\.\d+e[+-]\d+j(?:; 1 - cos .*? (\S+))?$',ln.strip())
        if m and cur: out[cur][(m.group(2),m.group(4))]=(m.group(5),m.group(6))
print('| D | Nx, M, beta | tensor l=0 even | tensor l=0 odd (1-cos) | vector l=1 odd (1-cos) |'); print('|---|---|---|---|---|')
for k,v in out.items():
    f=lambda key: (f"{float(v[key][0]):+.1e}"+(f" ({float(v[key][1]):.0e})" if v[key][1] else '')) if key in v else ''
    print(f"| {k[0]} | {k[1]}, {k[2]}, {k[3]} | {f(('tensor','even'))} | {f(('tensor','odd'))} | {f(('vector','odd'))} |")
