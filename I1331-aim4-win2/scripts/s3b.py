"""float64 border from the stored solution 3 with no cut before zero HOLD + 1: python s3b.py J WIDE HOLD NAME"""
import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
J, wide, hold, name = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
p = T.before_zero(SOL, 3)
count = [0]
frame, live, evolve = A.frame, A.live, A.evolve
def held_frame(f, C, Fz, lsz, gap):
    count[0] += 1
    return 2 * np.exp(lsz) if count[0] <= hold else frame(f, C, Fz, lsz, gap)
def held_live(f, F, ls):
    return 2.0 if count[0] <= hold else live(f, F, ls)
def run(*a, **k):
    count[0] = 0
    return evolve(*a, **k)
A.frame, A.live, A.evolve = held_frame, held_live, run
A.start = lambda R, f, sol, mode, eps, margin: T.data(SOL, 3, f, wide, p)
A.border(dict(refs='refs240/refs_J240.npz', J=J, sol='3', mode='1', eps='0', out='f10', name=name, mid='0', width='1e-4'))
