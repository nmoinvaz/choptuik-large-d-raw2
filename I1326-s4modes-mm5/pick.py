"""pick.py VECTORS LOG OUT K...: the vectors K of a file of `rtshoot modes` and their log lines, numbered from 0 again"""
import re, sys, numpy as np
f, log, out, ks = sys.argv[1], sys.argv[2], sys.argv[3], [int(k) for k in sys.argv[4:]]
k, n = (int(q) for q in np.fromfile(f, "<u8", 2)); a = np.fromfile(f, "<f8", offset=16).reshape(k, 2 + 2 * n)
with open(out + ".bin", "wb") as o:
    np.array([len(ks), n], "<u8").tofile(o); a[ks].astype("<f8").tofile(o)
L = open(log).read().splitlines(); keep = [l for l in L if not re.match(r"\s+(vector|by segment)", l)]
for j, q in enumerate(ks):
    i = next(i for i, l in enumerate(L) if l.startswith(f"  vector {q}:")); keep += [L[i].replace(f"vector {q}:", f"vector {j}:"), L[i + 1]]
open(out + ".log", "w").write("\n".join(keep) + "\n")
