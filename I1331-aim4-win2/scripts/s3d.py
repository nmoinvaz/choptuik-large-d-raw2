"""double-double (--dd) border from the stored solution 3, frame and live K times wider before zero HOLD + 1: python s3d.py J HOLD K NAME"""
import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
J, hold, K, name = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
p = T.before_zero(SOL, 3)
count = [0]
frame, live, evolve = A.frame, A.live, A.evolve
def wide_frame(f, C, Fz, lsz, gap):
    count[0] += 1
    return (K if count[0] <= hold else 1.0) * frame(f, C, Fz, lsz, gap)
def wide_live(f, F, ls):
    return (K if count[0] <= hold else 1.0) * live(f, F, ls)
def run(*a, **k):
    count[0] = 0
    return evolve(*a, **k)
A.frame, A.live, A.evolve = wide_frame, wide_live, run
A.start = lambda R, f, sol, mode, eps, margin: T.data(SOL, 3, f, 1.8, p)
A.border(dict(refs='refs240/refs_J240.npz', J=J, sol='3', mode='1', eps='0', out='r4', name=name, dd=True, mid=sys.argv[5], width='1e-13', tol='1e-28'))
