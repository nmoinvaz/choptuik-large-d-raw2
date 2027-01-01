# adds wide{k} and keep{k} to a refs npz made before refs wrote them: python addwide.py NPZ
import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
SOL = 'C:/Users/nathan/Source/out-aim12/raw2/I1326-flow-low-mm5/sol'
R = dict(np.load(sys.argv[1]))
f = A._flow(int(R['J']))
for k in (1, 2):
    S, R[f'wide{k}'], R[f'keep{k}'] = T.guess(SOL, k, f, A.CUT)
    print('solution', k, 'keep', R[f'keep{k}'], 'guess against stored state', np.abs(S - R[f'S{k}']).max())
np.savez(sys.argv[1], **R)
