# Forecasts (#1326, solution 5 from D 6 to 4)

## Before the first solve (written 2026-12-31 12:55 UTC)

Machine dh610-fedora. Nothing below D 6 has been solved.

**Period.** J = (n/2)(Delta/(2w) - 1), n = D - 2, w = 2 arcoth sqrt(D - 1). J is taken from hp/data/solutions_all_D.csv by a degree 4
polynomial in 1/(D - 2) through the five nearest stored rows (`fc/rules.py`). Two rules, `fc/forecast.py`:

- Rule A: at each D the J of the solutions rises by a constant step, J5 = 2 J4 - J3. Its backtest on solution 4 from solutions 2 and 3
  (`fc/rules2.py`): the miss of Delta is -0.0278 at D 6, -0.027 at 5.5, -0.005 at 5, -0.020 at 4.5, -0.058 at 4. It is the second difference
  e4 = (J4 - J3) - (J3 - J2) itself. Over D 5.75 to 4 e4 is between +0.001 and +0.028, so rule A is expected to lie below the solution.
- Rule B: A plus 0.75 e4. 0.75 is e5/e4 of the stored solution 5 at D 7, 6.5 and 6 (0.77, 0.73, 0.74). Its backtest is not available:
  the ratio e4/e3 is not steady (2.8 at D 6). B is a guess on that ratio.
- Given with the task: Delta(4) = 18.81 +- 0.03.

| D | rule A | rule B | field size on the cone, A | B |
|---|---|---|---|---|
| 5.75 | 11.1678 | 11.1902 | 2.4526 | 2.4582 |
| 5.5 | 11.9691 | 11.9895 | 2.6423 | 2.6474 |
| 5.25 | 12.8459 | 12.8590 | 2.8497 | 2.8529 |
| 5 | 13.7976 | 13.8012 | 3.0745 | 3.0754 |
| 4.75 | 14.8371 | 14.8385 | 3.3198 | 3.3201 |
| 4.5 | 15.9875 | 16.0022 | 3.5908 | 3.5945 |
| 4.25 | 17.2683 | 17.3055 | 3.8922 | 3.9015 |
| 4 | 18.6981 | 18.7415 | 4.2279 | 4.2388 |

The size is max |sqrt2 phi| on the cone from `reversal_chain.py`'s formula (size(0, Delta, D)) at the forecast period. The bar is 1e-3
against the size of the state's own cone fields.

Forecast: Delta(5) is within 0.03 of both A and B (two in three); Delta(4) is 18.70 to 18.80 (two in three), the forecast given with the task's 18.81
is not excluded. The area of the reversal at D 4 is w = 1.31696 within 1e-4 (the state's own: (1 - x) Delta / 2 with x the mean of g^2).
The size on the cone from the solved period meets the formula to 6e-4 or better at D 5.3 to 4 (as the 20 states of solutions 3 and 4).

**Time.** One point on 128 harmonics takes about 85 minutes on 3 threads for the two runs (notes, section 10), on a loaded machine
up to 150. At 6 threads in two lanes the walk reaches D 5 in about 12 hours and does not reach D 4 in 20 hours (two in three).

## D 6 reproduction (written 2026-12-31 13:10 UTC)

Start: rtshoot predict from the six stored 96-to-128 states (6.125 to 6.7), order 6 by 1/D. Its residual is 2.8e-5, constraint 1.1e-5.
Solved with scripts/solve.sh on 3 threads (run a: noise 1e-12 to 1e-19, run b: 1e-19 and 1e-22).

- Time: run a 60 to 120 min and run b 35 to 70 min on this loaded machine (mm5 took 51 and 33 min). Peak memory 4 to 5 GB.
- Result: Delta within 1e-8 of 10.465991947073 (two in three); rows error 1e-7 or below. The weak directions are held near the start,
  and the start differs from the stored one, so a miss of 1e-7 is possible (one in three).

## D 6 with fast settings (written 2026-12-31 13:58 UTC)

scripts/fast.sh on 5 threads from the same start: f64 factors, noise 1e-12,1e-16,1e-19, the last stage exact.
- Time: 25 to 50 min (t5's logs: 22 min at D 3.4 on 160 harmonics, 2.5 min at D 4.6 on 128 with fewer stages).
- Result: Delta within 1e-8 of 10.465991947073 with probability one in two; rows error below 3e-7 (two in three).
  The 1e-19 stage may leave Delta undetermined (the note), in which case a 1e-22 stage follows.

## D 6 result of the first run, and the second start (written 2026-12-31 15:13 UTC)

First start (six states 6.125 to 6.7): runs a and b ended at Delta 10.465967938, rows error 1.7e-8, 2.4e-5 below the stored 10.465991947.
Run a took 3835 s and run b 3479 s on 3 threads, peak 2.9 GB each; the forecast of time was 95 to 190 min, so 122 min is inside it.
The result forecast (within 1e-8 of the stored) missed: the solve keeps Delta near its start's.
Second start (res/r2, states 6.125 to 6.6 with 6.4205 in place of 6.7, residual 2.0e-5, Delta 10.466030): fast.sh on 3 threads.
- Forecast: it ends at Delta between 10.46598 and 10.46604 (it follows its start), with rows error below 1e-7; 30 to 60 min.

## Forecasts from t5, received 2026-12-31 15:35 UTC, before any state below D 6

- w = (1 - x) Delta/2 against 2 arcoth sqrt(D - 1): its miss changes sign at D 5.22 +- 0.1 and is below 3e-4 at D 5. D 5.25 and 5.125 are points to take.
- Largest |sqrt2 phi| at the center from the solved period P: 5.816 - 0.285 (P - 13.80) +- 0.007 at D 5; 9.482 - 0.155 (P - 18.81) +- 0.005 at D 4
  (reversal_chain.py cone writes it as size_at_center). From notes/PERIOD_CLOSURE.md on main.

## D 6 from both end states (written 2026-12-31 16:29 UTC)

The second start's solve was stopped at its 7th Jacobian (Delta 10.466029202, res/r2/VOID.txt). From t5's reasoning: sigma_min 1.9e-14 at D 6, so
a period error of 2.4e-5 changes the equations by 5e-19 and stages ending at 1e-19 cannot see it.
scripts/cont.sh, 4 threads each, exact factors, noise 1e-22,1e-24,1e-26, tol and pass 1e-9, from the stored walk/M128/6.rts (10.4659919471) and from mine (res/r1/6.rts, 10.4659679378).
- Result: the two meet within 1e-7 (one in two), at a value in 10.46596 to 10.46598 (t5's forecast from D 6.25 up); if they do not, the 1e-26 stage
  diverges on 128 points as 1e-24 did before (the note), and the next steps are the last node 0.85 and 160 harmonics.
- Time: 1 to 3 hours each; peak 3 to 4 GB.

## Forecast from t5 on the stored periods, received 2026-12-31 16:37 UTC, before any polish

D 7 is 8.2782896 +- 3e-7, not the stored 8.278286184. The stored points at 6.5, 6.6, 6.7 are off by up to about 1e-6.
Plan after D 6 has met: polish with exact factors, noise to 1e-26, tol 1e-9, D 7 first, then 7.5, 6.7947, 6.7, 6.6, 6.5, 6.4205, 6.35, 6.25, 6.125,
and 6.6 also from a start 1e-5 away. Report old, new and the error by the rows.

## Scores (written 2026-12-31 18:48 UTC)

| forecast | outcome | scored |
|---|---|---|
| D 6 exact two runs: 95 to 190 min, peak 4 to 5 GB | 3835 + 3479 s = 122 min, peak 2.9 GB | time hit, memory below the range |
| D 6 exact: Delta within 1e-8 of 10.465991947073 | 10.46596793780, 2.4e-5 below | missed |
| D 6 fast: 25 to 50 min, rows error below 3e-7 | NOT SOLVED after 16 Jacobians, 8943 s | missed |
| second start ends in 10.46598 to 10.46604, rows below 1e-7, 30 to 60 min | 10.4660292 at the 7th Jacobian, rows 1.5e-8, stopped after 76 min | value and rows hit, time missed |
| the two end states meet within 1e-7 at 1e-26 | stopped in the 1e-22 stage, 2.4e-5 apart | not met |
| t5: D 7 is 8.2782896 | not run here; t5 withdrew it | not scored |
| Delta at D 5.75 to 4, w sign change, center sizes | no state below D 6 solved here | not scored |
