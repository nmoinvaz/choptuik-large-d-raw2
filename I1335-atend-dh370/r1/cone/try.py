import sys, time, warnings
warnings.simplefilter("ignore")
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/atend/solver/newmath")
import cone_match as C
from cone_match_bg import Background
path, l, re, im = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
UC, us, rho = (float(v) for v in sys.argv[5:8])
Background.UC = UC
Background.XC = float(sys.argv[8])
T0 = time.time()
bg = Background(path, ku=160, h=float(sys.argv[9]))
p = C.Problem(bg, l, J=12, us=us, rho=rho, ku=36)
p.build()
print("built", round(time.time() - T0), flush=True)
lam, ok, fixed = p.solve(complex(re, im), say=lambda *a: print(*a, flush=True))
print("RESULT", l, lam, ok, round(time.time() - T0), flush=True)
