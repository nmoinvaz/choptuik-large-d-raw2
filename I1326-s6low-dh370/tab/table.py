# the misses of the RT solves at D 7.2 and D 7.4 against the flow program; reads the logs, prints the table
import re, glob
from decimal import Decimal as Dm
o = '/home/nathan/Source/out-s6low/'
def per(f):
    return Dm(re.findall(r'^(?:NOT )?SOLVED D [\d.]+ period (\S+)', open(f).read(), re.M)[0])
def rt(n):
    return Dm(re.search(r'^SOLVED.*? Delta (\S+) M', open(o + f'r4/{n}/log').read(), re.M)[1])
def rows(n):
    return re.search(r'error by the rows (\S+?);', open(o + f'r4/{n}/log').read())[1]
g1, g2 = per(o + 'f2/log_G1'), per(o + 'f2/log_G2')
print('flow D 7.2  G1', g1, ' G2', g2, ' G2-G1 %.3e' % (g2 - g1))
for n, start in (('7.2A', '9.246592'), ('7.2B', '9.246597')):
    d = rt(n)
    print(f'RT {n}: start {start}  solved {d}  rows error {rows(n)}  miss vs G2 {float(d - g2):+.3e}  vs G1 {float(d - g1):+.3e}  start miss vs G2 {float(Dm(start) - g2):+.3e}  miss/rows {float(abs(d - g2)) / float(rows(n)):.1e}')
print('A - B %.3e' % float(rt('7.2A') - rt('7.2B')))
f74 = per(o + 'f3/log')
s74 = Dm('8.874014998613'); r74 = Dm('8.8740149987726')
fl = Dm(open(o + 'flow/s6_7.4.txt').read().split('\n')[2].split()[0]) * 2
print('flow D 7.4  G1', fl, ' G2', f74, ' G2-G1 %.3e' % float(f74 - fl), ' G2 - stored log-grid %.2e' % float(f74 - s74), ' G2 - RT milestone %.2e' % float(f74 - r74))
