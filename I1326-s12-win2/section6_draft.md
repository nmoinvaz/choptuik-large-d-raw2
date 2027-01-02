
## 6. Solution 12, a blind test

The period of solution 12 at D = 20 was written down before any solve of it at finite D: **4.2178**
(`solver/inner_conv/data/step_dip_forecast.csv`, from the step of [STEP_FIXED_D.md](STEP_FIXED_D.md)).  Forecasts with
the three numbers at the D on the way were stored before too (`data/s12_forecast.csv`, `s12_forecast.py`).

**The forecast holds** (*numerical evidence*).  Solution 12 at D = 20 has Δ = **4.217615689**, so 4.2178 misses by
0.004%.  The three numbers give 4.219093 there and miss by 0.035%.

| D | solved period | miss of `limit_next.py` (%) | miss with the three numbers (%) |
|---|---|---|---|
@@TABLE@@

Each miss is (solved − forecast) / solved (`data/s12_score.csv`, `s12_forecast.py score`).  The three numbers were
fitted to solutions 4 to 11 at D = 14 and 20.  They hold for solution 12 from D = 20 to 100 within 0.1%, and at
D = 300 and 1000, far above their range, they miss by up to 2.2%.  The step from solution 11 at D = 20, times
(D − 2)^1.5, is 14.454, against 14.466 forecast.

**How it was solved.**  The center series (`solver/inner_conv/ladder`, driven by `s12_walk.py`) follows solution 12
from D = ∞.  Down to D = 26 each point has its M and J steps below 10⁻⁶ (`hp/data/points_series_s12.csv`, 35 points).
From D = 25 down each solve is listed with the one it started from (`data/s12_low.csv`, `s12_walk.py low`).

**The value at D = 20** (*numerical evidence*):

| M | J | start | period |
|---|---|---|---|
@@CHECKS_TABLE@@

M = 113 and 121 agree to 2.2×10⁻⁸.  Below them the period swings with M and does not approach steadily: M = 97 alone
is 7×10⁻⁵ off.  J = 3800 moves the period by 4×10⁻¹⁰ at M = 97 and at 121.  A start moved by 10⁻⁵ returns, at M = 97
and at 121.  Higher up the error is smaller.  From M = 97 to 105 the period moves by 2.4×10⁻⁶ at D = 22 and by 1.5×10⁻⁵ at D = 21, where
M = 113 then moves it by 2.0×10⁻⁸ more.  The solves at D = 23 to 24.5 have no step in M.

**It is solution 12.**  The branch is continuous from D = ∞, and each start is a polynomial in 1/(D − 2) through the
points before it.  From D = 24.5 to 22 the period that the solve finds is within 1.1×10⁻⁶ of that polynomial.  Three
times a step in D that was too long ended on another root, at D = 32, 36 and 39.  Those roots are solution 11, within
2.1×10⁻⁸ of its stored periods (`s12_walk.py refused`), so the branch followed lies above solution 11.  The number of
sign changes of the field at the center does not tell solutions 9 to 12 apart, and was not used.

**Too few powers look like a failed solve or a wrong period.**  At D = 21, J = 2400 gave 4.016088 and J = 2700 gives
4.016045; at M = 105, J = 3000 then moves it by only 2.7×10⁻⁸.  At D = 24, J = 1420 did not converge and J = 1800 did.
At D = 20, J = 2600 leapt to another root and J = 3400 converged.

**The collocation solver.**  `log_chain.py --exact` converges at D = 30 and 25, within 1.4×10⁻⁸ and 1.3×10⁻⁷ of the
series (`hp/data/points_log_s12.csv`).  At D = 25.5, 24.75, 24, 20.5 and 20, from predicted starts or series states, it
did not converge: the steps did not fall, or grew.  Why is not known, and the value at D = 20 therefore rests on the
series alone.  With a loose `--tol` it stops at the first small step, far from a solution: at D = 25 two such values
differed by 2.6×10⁻⁵.
