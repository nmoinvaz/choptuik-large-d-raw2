import sys
sys.path[:0] = ["D:/Worktrees/choptuik-large-d/s12/solver/inner_conv", "D:/Worktrees/choptuik-large-d/s12/hp"]
sys.argv = sys.argv[:1]
import s12_forecast as S
c = S.numbers()
for k in (11, 12, 13, 14):
    for D in (24.0,):
        plain = S.N.periods(k, [D]).get(D); three = S.N.periods(k, [D], phase=lambda w: S.P.formula(c, k, D)).get(D)
        print(f"solution {k} D {D:g}: law {plain:.6f}  with the three numbers {three:.6f}")
