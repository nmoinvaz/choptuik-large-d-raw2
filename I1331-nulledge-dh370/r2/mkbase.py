import os, sys, time
import numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter")
import near_null as nn
name, cont, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
out = "/home/nathan/Source/out-nulledge/base"
st = os.path.join(nn.STORE, "in/I1331-tuned-win2/st/")
t = time.time()
P = nn.Profile(st + {"s1": "s1_D12_M25_J130_a0.07.npz", "s2": "s2_D12.npz"}[name], st + "like.npz",
               cache=os.path.join(nn.STORE, "prof_%s.npz" % name))
tau0 = 53 * P.delta / 256
xe, win = nn.CONTS[cont]
r, phi, R1, x = nn.cone_field(nn.ConeData(P, tau0, sub=2), K, xe, win)
S = np.max(np.abs(phi[r <= R1]))
np.savez(os.path.join(out, "base_%s_c%d_K%d.npz" % (name, cont, K)), r=r, phi=phi, R1=R1, S=S, delta=P.delta, tau0=tau0)
print("base %s cont %d K %d R1 %.12g S %.12g edge %.12g  %.1f s" % (name, cont, K, R1, S, r[-1], time.time() - t))
