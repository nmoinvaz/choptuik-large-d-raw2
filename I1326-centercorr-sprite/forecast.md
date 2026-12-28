# forecast.md (task centercorr, #1326)

## 2026-12-28 10:54 UTC, before the hierarchy run (hrun.py 0.0454)
Run: eps-hierarchy y = y0 + eps y1 + eps^2 y2 from closed-form data at S = 0, theta_0 = 0.0454 (solution 24's), nu = 0 and 1, to S = 3. Expected time 2 to 10 min.
Forecast: a(S) = [(C^2-1)/(closed-1) - 1] omega^2 at nu = 0 is +0.03, +0.06, +0.07 at S = 0.02, 0.05, 0.12 (as the nonlinear truncated run gave), and
then falls to about -0.4 at S = 1 and -0.65 at S = 2 as the D = infinity states of solutions 8 to 47 do (n24: -0.38, -0.66). A miss of more than 0.1 at S >= 1 means the hierarchy
is not valid there. b(S) (nu part) is +0.6 to +1.0 at S = 0.05 to 0.12 (the finite-D states: dev*n of +0.3, +0.6, +1.0 at S = 0.02, 0.05, 0.12 less a/nu).

## 2026-12-28 11:12 UTC, hierarchy table, 10 values of theta_0 (0.008 to 0.25), nu = 0 and 1, S to 8 (limit_center.py hier, 3 processes)
Expected time: about 5 to 10 minutes per theta_0 (the run at 0.0454 to S = 3 took 160 s per nu), so 25 to 40 minutes in all.
Forecast: a(S) at S = 1 and 3 changes by less than 20% between theta_0 = 0.03 and 0.07 (the D = infinity states, theta_0 0.038 to 0.069, change by 10%); b(S) is about -1.8 at S = 0.02 for every theta_0 (0.0454: -1.83).
The runs for theta_0 below 0.012 may lose digits at S above 4 (C0^2 against the closed form: watch the column).

## 2026-12-28 11:30 UTC, before `law gaps` and `law table` (written before the full hierarchy table exists)
Gaps of the 16 states (phase turns, limit_next): +0.016 to +0.059, size -0.48 to +0.13.  The terms I derive are the derivative-of-C^2 changes at the cone (S about 0.05 to 0.13) and the larger-S part of the size integral.
Forecast: (1) the phase gap falls in absolute value at 10 or more of the 16 states, and the mean abs phase gap goes from 0.036 to between 0.010 and 0.030.  (2) The size gap changes by 0.1 to 0.4 in either
direction; no forecast of sign (the S < 0 part is not derived and is held at the closed form, so the size part is the less trustworthy one).  (3) `law table`, solutions 3 to 11: mean abs miss over all 103 rows
2.40% -> between 1.5% and 2.3%; at k/n above 0.4 from 7.76% to between 4% and 7%; at k/n up to 0.15 it stays within +-0.1% of 0.47%.  (4) If the phase gap rises at 6 or more states, the terms are not a success, whatever the table does.

## Scores, 11:50 UTC
Hierarchy table (forecast 10:54 for theta_0 0.0454 and 11:12 for the grid): a(S) at S = 0.02, 0.05, 0.12: forecast +0.03, +0.06, +0.07, got +0.033, +0.060, +0.073: hit.  a(1) and a(2) forecast -0.4, -0.65: got -0.345, -0.628 against the states' -0.38, -0.66: hit (bar 0.1).
a(1), a(3) changing by less than 20% between theta_0 = 0.03 and 0.07: a(1) -0.291 -> -0.413 (42%), a(3) -0.651 -> -0.828 (27%): missed.  b(0.02) about -1.8 for every theta_0: -1.75 to -1.89: hit.
Run time forecast 25 to 40 minutes: 11:11 to 11:47 (36 minutes for ten values on 3 + 1 cores): hit.
Not written before the run: the comparison of the order-2 evolution from closed-form data with the three numbers of the task (-1.1%, -0.5%, -0.4% at S = 0.02): it gave -1.06%, -0.51%, -0.38% after I had read them.

## Scores of the 11:30 forecast, 12:05 UTC
(1) Phase gap smaller in absolute value at 10 or more of 16 states: 13 of 16.  Mean abs from 0.0325 (I wrote 0.036) to 0.0136: inside 0.010 to 0.030.  Hit.
(2) Size gap changes by 0.1 to 0.4: the terms add +0.20 to +0.43 at the 16 states (all positive); mean abs size gap 0.177 -> 0.153, larger at 6 of 16.  Hit on size, no forecast of sign.
(3) Table, solutions 3 to 11: all 103 rows 2.40% -> 1.5 to 2.3%: missed, only 76 rows have a corrected period (27 end early) and their mean is 0.62% -> 1.25%.
    k/n above 0.4 from 7.76% to 4 to 7%: missed, no rows.  k/n up to 0.15 within +-0.1% of 0.47%: got 0.357%: missed (lower).  The 0.15 to 0.4 range, which I did not forecast separately, got worse: 0.84% -> 2.54%.
(4) Phase gap rose at none of 16 states in absolute value except 3 of 16 (solutions 4, 5, 5 by 0.002 to 0.004 turns): fine.
