"""one border with the frame K times wider: python wide.py K J mode eps name [sol]"""
import sys, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
K, J, mode, eps, name = float(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
T.FRAME, T.LIVE = 20 * K, 24 * K
A.border(dict(refs='refs240/refs_J240.npz', J=J, sol=sys.argv[6] if len(sys.argv) > 6 else '2', mode=mode, eps=eps, margin=__import__('os').environ.get('MARGIN', '1'), out=__import__('os').environ.get('OUT', 'f5'), name=name, mid='0', width='1e-6'))
