import sys
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/wip-i1336-rust/solver/inner_conv")
from ladder_n import fit, read, write

src, dst, M, J = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
_, _, a, w, Y, Z = read(src)
write(dst, M, J, a, w, fit(Y, M, J), fit(Z, M, J))
