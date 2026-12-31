import sys, time, warnings
warnings.simplefilter("ignore")
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/atend/solver/newmath")
import cone_match as C
from cone_match_bg import Background
path, l, re = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
ims = [float(v) for v in sys.argv[4].split(",")]
Background.UC, Background.XC = 0.15, 0.003
T0 = time.time()
bg = Background(path, ku=160, h=5e-5)
p = C.Problem(bg, l, J=12, us=0.1, rho=0.1, ku=36)
p.build()
print("built", round(time.time() - T0), flush=True)
for im in ims:
    lam, ok, fixed = p.solve(complex(re, im), maxit=12)
    print("GUESS", re, im, "RESULT", l, "%.6f %.6f" % (lam.real, lam.imag), ok, round(time.time() - T0), flush=True)
