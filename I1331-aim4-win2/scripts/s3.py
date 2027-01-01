"""float64 border from the stored solution 3: python s3.py J WIDE NAME [K]"""
import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
J, wide, name, K = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
T.FRAME, T.LIVE = 20 * K, 24 * K
p = T.before_zero(SOL, 3)
def start(R, f, sol, mode, eps, margin):
    return T.data(SOL, 3, f, wide, p)
A.start = start
A.border(dict(refs='refs240/refs_J240.npz', J=J, sol='3', mode='1', eps='0', out='f9', name=name, mid='0', width='1e-4'))
