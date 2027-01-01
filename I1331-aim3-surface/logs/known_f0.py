"""the known case's float64 border from the stored run's own start data, and from this machine's"""
import sys
import numpy as np
sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT
F0 = np.load('stored_s2/lo.npz')['F0']
AT.start = lambda *a: F0
raise SystemExit(AT.border(dict(refs='in/refs12/refs_J80.npz', J='80', out='known', sol='2', mode='2', eps='1e-3', name='s2_m2_e1e-3_storedF0',
                                mid='-0.000333335', width='1e-7', tol='1e-15')))
