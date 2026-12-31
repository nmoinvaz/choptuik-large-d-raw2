"""forecast.py: the period of solution 5 at D 5.75 to 4 by two rules, and the field's size on the light cone from each.

Rule A: at each D the J of the solutions rises by a constant step, J5 = 2 J4 - J3, with J = (n/2)(Delta/(2w) - 1), n = D - 2, w = 2 arcoth sqrt(D - 1).
Rule B: A plus 0.75 times the second difference of J that solution 4 has there, e4 = (J4 - J3) - (J3 - J2); 0.75 is the ratio e5/e4 of the stored
solution 5 at D 6 to 7 (0.74, 0.73, 0.77). Backtest of rule A on solution 4 (from 1, 2, 3): its miss is e4 in J.
J of each solution at D: the polynomial of degree 4 in 1/(D - 2) through the five nearest stored rows of hp/data/solutions_all_D.csv.
Float64 only."""
import math, sys
from data import J, Delta_of, w
from rules import Jcurve
sys.argv = sys.argv[:1]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/s5low/solver/newmath")
import reversal_chain as RC

rows = []
for D in (5.75, 5.5, 5.25, 5.0, 4.75, 4.5, 4.25, 4.0):
    j2, j3, j4 = (Jcurve(s, D) for s in (2, 3, 4))
    e4 = (j4 - j3) - (j3 - j2)
    a, b = 2 * j4 - j3, 2 * j4 - j3 + 0.75 * e4
    Da, Db = Delta_of(D, a), Delta_of(D, b)
    rows.append((D, Da, Db, e4, RC.size(0, Da, D), RC.size(0, Db, D)))
print("D      Delta_A    Delta_B   e4(J)    2A_cone_A  2A_cone_B   (size = max|sqrt2 phi| on the cone)")
for r in rows: print(f"{r[0]:<6} {r[1]:.4f}   {r[2]:.4f}   {r[3]:+.4f}   {r[4]:.4f}   {r[5]:.4f}")
print(f"w at D 4: {w(4.0):.5f}")
