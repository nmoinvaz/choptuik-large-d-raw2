# the run of the held-end control that ends in nan: the tail of its record
import sys
import numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T4, aim_tune as A, one_strength as OS
import gmpy2
gmpy2.get_context().precision = OS.PREC
R = np.load('refs240/refs_J240.npz')
f = A.DDFlow(160, cache='r3/cache')
p, aim = gmpy2.mpfr('-1.1475185443711813874341461001947494479633696181758265450615e-05'), 0.235897673117
F0 = A.start(R, f, 2, 2, -1e-3, 1.0)
r = A.evolve(f, f.load(F0, p), T4.NUMBERS['CUT'], aim=aim, sample=10)
rec = np.array(r['record'])
print(r['why'], 'end', r['end'], 'T - end', aim - r['end'], 'zeros', len(r['zeros']), 'top', r['top'], 'samples', len(rec))
z = r['zeros']
for i, q in enumerate(z):
    print('zero', i + 1, 'T-u %.3e gap %.3e ratio %.4f peak %.4f' % (aim - float(q['u']), float(q['gap']), float(q['gap'] / z[i - 1]['gap']) if i else 0, float(q['peak'])))
print('   T-u        phi0      (T-u)dphi/du   2m/r     s/(T-u)')
for row in list(rec[-400::25]) + list(rec[-4:]):
    u, phi, du, mu, s = row
    print('%.3e %+.4f %+.4f %.4f %.3f' % (aim - u, phi, (aim - u) * du, mu, s / (aim - u)))
