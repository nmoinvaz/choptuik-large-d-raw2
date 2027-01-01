"""the record of one border end: python trace.py DIR END"""
import sys, numpy as np
z = np.load(f'{sys.argv[1]}/{sys.argv[2]}.npz')
r = z['record']
print('u, phi(0), dphi/du, max 2m/r, s;  zeros at u', np.round(z['u'], 6), 's', z['s'], 'end', z['end'], z['why'])
for row in r[:: max(len(r) // 30, 1)]:
    print('  %.6f %+.4f %+.3e %.3f %.2e' % tuple(row))
print('  %.6f %+.4f %+.3e %.3f %.2e  (last)' % tuple(r[-1]))
